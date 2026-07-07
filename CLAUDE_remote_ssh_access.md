# 外網 SSH 連回家用 WSL2 設定紀錄(Oracle VPS + WireGuard relay)

> 目標:家用 Windows 11 + WSL2 在 CGNAT(無公網 IP、路由器無法 port forward)環境下,讓外部裝置能安全 SSH 連回來,順便讓 Ollama / Dify 也能從外面存取。免費開源優先,退而求其次用一台每月小額付費的 VPS 當中繼。

## 架構總覽

```
外部裝置(例:ZEPHYRUS-G14) --WireGuard--> VPS(Oracle,固定公網IP) 10.10.0.1 --WireGuard--> 家用 WSL2 10.10.0.2
                                                                                                  ├─ sshd :22
                                                                                                  ├─ Ollama :11434
                                                                                                  └─ Dify(Docker) :8180
```

- VPS 是唯一需要公網 IP 的一方,家裡跟外部裝置都是「主動撥出去」連 VPS,VPS 負責在兩者之間轉發封包 —— 這是即使雙邊都在 CGNAT 後面也能互通的關鍵。
- SSH / Ollama / Dify 全部只在 WireGuard 私網(`10.10.0.0/24`)內開放,不對公網暴露任何 port。
- WireGuard 直接裝在 **WSL2 裡面**(不是 Windows host),不依賴 WSL2 鏡像網路模式,靠 WSL2 本身既有的 outbound 連線打通。

---

## 1. 建立 VPS(Oracle Cloud Always Free)

- Compute → Instances → Create Instance
- Image:**Ubuntu 24.04**(或 22.04)
- Shape:**VM.Standard.E2.1.Micro**(AMD,Always Free)—— 優先選這個而不是 Ampere A1,避免東京/大阪機房常見的「容量不足建立失敗」問題,WireGuard relay 的負載也用不到 Ampere 的規格
- Networking:Create new VCN → Create new public subnet,勾選自動指派 Public IPv4
- Add SSH keys:Generate a key pair for me,立刻下載私鑰,妥善保管在 `~/.ssh/`(不要留在任何 git repo 目錄下)
- 建立後記下 **Public IP**(本次記錄為 `64.110.115.129`,實際依你建立的為準)

---

## 2. VPS 端網路設定

### 2a. OCI Security List(雲端層防火牆)

在該 VCN 的 Security List 新增 Ingress Rule:

| Source CIDR | Protocol | Port | 用途 |
|---|---|---|---|
| 0.0.0.0/0 | UDP | 51820 | WireGuard |
| 0.0.0.0/0 | TCP | 22 | 管理用 SSH(預設就有) |

> **雷 1**:Oracle 的 Ubuntu image 內建 `iptables-persistent`,OS 層防火牆預設只放行 TCP 22,其餘一律 REJECT。就算 Security List 開了 UDP 51820,VPS 自己的 iptables 還是會擋掉,必須額外處理(見下)。

### 2b. VPS 內 OS 層防火牆

```bash
sudo iptables -I INPUT -p udp --dport 51820 -j ACCEPT
sudo netfilter-persistent save
```

驗證方式:`sudo iptables -L INPUT -n -v --line-numbers`,確認 UDP 51820 的 ACCEPT 規則排在任何 REJECT 規則**之前**。

---

## 3. VPS 端安裝 WireGuard(relay)

```bash
sudo apt-get update -qq && sudo apt-get install -y wireguard
umask 077
wg genkey | sudo tee /etc/wireguard/vps.key | wg pubkey | sudo tee /etc/wireguard/vps.pub
```

`/etc/wireguard/wg0.conf`:

```ini
[Interface]
Address = 10.10.0.1/24
PrivateKey = <VPS_PRIVATE_KEY,從 vps.key 讀出來填入>
ListenPort = 51820
PostUp = sysctl -w net.ipv4.ip_forward=1; iptables -I FORWARD 1 -i wg0 -o wg0 -j ACCEPT
PostDown = iptables -D FORWARD -i wg0 -o wg0 -j ACCEPT 2>/dev/null || true

[Peer]
# 家用 WSL2
PublicKey = <WSL2_PUBLIC_KEY>
AllowedIPs = 10.10.0.2/32

[Peer]
# 外部裝置(例:ZEPHYRUS-G14)
PublicKey = <外部裝置_PUBLIC_KEY>
AllowedIPs = 10.10.0.3/32
```

```bash
sudo chmod 600 /etc/wireguard/wg0.conf
sudo systemctl enable --now wg-quick@wg0
```

> **雷 2(最容易踩,查了很久)**:`PostUp` 裡如果寫成 `iptables -A FORWARD ...`(用 `-A` append),規則會被加在 Oracle 預設「REJECT 全部」規則的**後面**,導致轉發規則形同虛設 —— VPS 自己收發正常(走 INPUT/OUTPUT chain),但兩個 Peer 之間互相「借道」VPS(走 FORWARD chain)會被拒絕,對方會看到 `Destination Host Prohibited`。**一定要用 `-I FORWARD 1`(插入最前面)**,不能用 `-A`。

---

## 4. WSL2(家用主機)端設定

### 4a. 裝 WireGuard + openssh-server

```bash
sudo apt-get update -qq && sudo apt-get install -y wireguard openssh-server
sudo mkdir -p /etc/wireguard
sudo bash -c 'umask 077; wg genkey | tee /etc/wireguard/wsl2.key | wg pubkey > /etc/wireguard/wsl2.pub'
```

`/etc/wireguard/wg0.conf`:

```ini
[Interface]
Address = 10.10.0.2/24
PrivateKey = <WSL2_PRIVATE_KEY>

[Peer]
PublicKey = <VPS_PUBLIC_KEY>
Endpoint = <VPS公網IP>:51820
AllowedIPs = 10.10.0.0/24
PersistentKeepalive = 25
```

```bash
sudo chmod 600 /etc/wireguard/wg0.conf
sudo systemctl enable --now wg-quick@wg0
```

`PersistentKeepalive = 25` 是必要的,靠它維持住 CGNAT 後面 WSL2→VPS 的 NAT 對應,VPS 才能主動把封包轉回來。

### 4b. sshd 鎖緊

```bash
sudo sed -i -E 's/^#?PasswordAuthentication.*/PasswordAuthentication no/' /etc/ssh/sshd_config
grep -qE '^PasswordAuthentication' /etc/ssh/sshd_config || echo 'PasswordAuthentication no' | sudo tee -a /etc/ssh/sshd_config
sudo sshd -t && sudo systemctl restart ssh
```

把外部裝置的 SSH 公鑰加進 `~/.ssh/authorized_keys`。

> **雷 3**:較新版 OpenSSH(Ubuntu 24.04 預設)拿掉了舊式 `ssh-rsa`(SHA-1)簽章演算法。如果外部裝置用的是傳統 RSA 金鑰,登入會報 `signature algorithm ssh-rsa not in PubkeyAcceptedAlgorithms`。快速解法(在 sshd_config 加一行):
> ```
> PubkeyAcceptedAlgorithms +ssh-rsa
> ```
> 更乾淨的做法是外部裝置改用 `ssh-keygen -t ed25519` 產生新金鑰,不用碰伺服器設定。

> **雷 4**:Linux 帳號名稱大小寫敏感。Windows 端 SSH client 若沒有在設定裡明確寫 `User`,預設會用 Windows 的帳號名稱登入(可能是大寫開頭,例如 `Kin`),但 WSL2 上的帳號是小寫 `kin`,會直接 `Permission denied`。SSH config 一定要明確寫 `User kin`。

---

## 5. 外部裝置端設定 WireGuard

設定內容(同一份,兩種平台通用):

```ini
[Interface]
PrivateKey = <外部裝置_PRIVATE_KEY>
Address = 10.10.0.3/24

[Peer]
PublicKey = <VPS_PUBLIC_KEY>
Endpoint = <VPS公網IP>:51820
AllowedIPs = 10.10.0.0/24
PersistentKeepalive = 25
```

**要看這台外部裝置平常是用來做什麼決定裝在哪裡**:
- 只是要 SSH 進去跑指令(CLI 為主)→ 裝在該裝置的 **WSL2 裡面**(`wg-quick`)即可。
- 想用 Windows 原生瀏覽器 / VS Code 桌面版直接連(GUI 為主)→ 一定要裝在 **Windows 原生**(官方 WireGuard App 匯入同一份設定檔),因為 WSL2 的網路介面只存在 WSL2 自己的網路空間裡,Windows 原生程式完全看不到,裝在 WSL2 裡面的話瀏覽器/桌面版 App 一律連不到。

兩種不能同時開(同一把私鑰身份會互相搶連線),要切換時記得先把另一邊的 `wg-quick down`。

---

## 6. 要啟動的 Service 清單

| 主機 | Service | 啟用方式 | 備註 |
|---|---|---|---|
| VPS | `wg-quick@wg0` | `systemctl enable --now wg-quick@wg0` | relay 核心 |
| WSL2 | `wg-quick@wg0` | `systemctl enable --now wg-quick@wg0` | 連回 VPS 的隧道 |
| WSL2 | `ssh.socket` | Ubuntu 24.04 預設用 socket activation,裝完 `openssh-server` 就已 enabled | 用 `systemctl is-enabled ssh.socket` 確認,不是查 `ssh.service` |
| WSL2 | `ollama` | 見下方自訂 systemd unit | 官方 install script 沒用、手動裝 binary 的情況需要自己寫 |
| Windows | Docker Desktop | Settings → General →「Start Docker Desktop when you sign in」 | Dify 全部容器是 `restart: always`,Docker Desktop 一起來容器就自己回來 |

### Ollama systemd unit(`/etc/systemd/system/ollama.service`)

```ini
[Unit]
Description=Ollama Service
After=network-online.target

[Service]
ExecStart=/home/kin/.local/bin/ollama serve
User=kin
Restart=always
RestartSec=3
Environment=HOME=/home/kin
Environment=PATH=/home/kin/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now ollama
```

> **雷 5**:用終端機貼多行指令(heredoc/printf)時,長行或特定符號偶爾會被貼壞、吃掉空格,例如 `ExecStart=.../ollama serve` 變成 `.../ollamaserve`,systemd 會報 `status=203/EXEC`(找不到可執行檔)。寫完設定檔養成習慣 `cat` 出來目視核對一次,尤其是路徑跟指令那幾行。

Dify 本身跑在 Docker Desktop(WSL2 backend)裡,`docker-compose.yaml` 內建 `restart: always`,不需要另外寫 systemd service,只要 Docker Desktop 有跟著 Windows 開機啟動即可。

---

## 7. 開機保活設定

- `%UserProfile%\.wslconfig` 加(或確認已有):
  ```ini
  [wsl2]
  vmIdleTimeout=-1
  ```
  關掉 WSL2 閒置自動關機(預設無 process 幾秒後會關掉底層輕量 VM)。
- Windows 電源選項:插電時「睡眠」設為「永不」。
- **工作排程器(Task Scheduler)** 建一個工作:
  - 觸發程序:在啟動時
  - 動作:程式 `wsl.exe`,引數 `-d <distro名稱> -- true`
  - 一般頁籤勾選「不論使用者登入與否均執行」+「使用最高權限」
  - 用途:確保 Windows 開機後,就算沒有人手動開 WSL2 終端機,WSL2 這個輕量 VM 也會被喚醒一次,搭配 `vmIdleTimeout=-1` 之後就會一直保持活著,裡面的 systemd 服務(`wg-quick@wg0`、`ssh.socket`、`ollama`)才會真的啟動。
- Docker Desktop → Settings → General →「Start Docker Desktop when you sign in」打勾。

---

## 8. 驗證方式(到 SSH 互通為止)

1. 外部裝置連上與家用網路**不同**的網路(例如手機熱點),確保是真的走公網,不是同一區網。
2. 帶起 WireGuard(WSL2 用 `systemctl start wg-quick@wg0` / Windows 用 WireGuard App 的 Activate)。
3. `ping 10.10.0.2`(從外部裝置 ping 家用 WSL2)應該要通。
4. VPS 端 `sudo wg show` 應該兩個 Peer 都有 `latest handshake` 跟 `transfer` 數字在跳動。
5. `ssh kin@10.10.0.2` 應該直接用金鑰登入成功,不用密碼。
6. 重開一次 Windows(或至少讓它閒置一段時間),重複第 3、5 步,確認保活設定真的有效。

---

## 附註

Ollama 直接對外的 API(不透過 SSH):把 `OLLAMA_HOST=0.0.0.0:11434` 加進 ollama 的 systemd unit,外部裝置連上 WireGuard 後直接 `curl http://10.10.0.2:11434/api/tags` 即可,同樣全程走加密通道。Dify 的網頁介面同理,直接開 `http://10.10.0.2:8180`。
