#!/usr/bin/env encoding=utf-8
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
比較 Ollama 測試 (20260623_233954) vs Dify 測試 (20260630_104732) vs Hermes Mac 測試 (20260625_150228)
柱狀圖排序：Ollama, Dify, Hermes，並在柱狀圖上方標記後端名稱與時間。
移除 Deepseek-R1 數據。
"""
import os
import sys
import numpy as np
import pandas as pd
import platform
from collections import OrderedDict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

# 準確率級距顏色對照 (依使用者指定)
ACC_BAND_COLORS = OrderedDict([
    ("100%",   "#22c55e"),  # 🟢 100%
    ("95~99%", "#a855f7"),  # 🟣 95~99%
    ("90~95%", "#3b82f6"),  # 🔵 90~95%
    ("85~90%", "#eab308"),  # 🟡 85~90%
    ("80~85%", "#f97316"),  # 🟠 80~85%
    ("<80%",   "#dc2626"),  # 🔴 <80%
])

def _acc_band(acc_pct):
    if acc_pct >= 100.0:
        return "100%"
    if acc_pct >= 95.0:
        return "95~99%"
    if acc_pct >= 90.0:
        return "90~95%"
    if acc_pct >= 85.0:
        return "85~90%"
    if acc_pct >= 80.0:
        return "80~85%"
    return "<80%"

def fmt_acc(val):
    if val == 100.0:
        return "100%"
    return f"{val:.1f}%"

def setup_matplotlib():
    import matplotlib
    import matplotlib.font_manager as fm
    # 嘗試載入 Windows 的微軟正黑體/微軟微黑體，解決 WSL/Linux 環境缺乏中文字型導致圖表中文亂碼的問題
    for font_path in [
        "/mnt/c/Windows/Fonts/msjh.ttc",
        "/mnt/c/Windows/Fonts/msyh.ttc",
        "/mnt/c/Windows/Fonts/msjh.ttf",
        "/mnt/c/Windows/Fonts/msyh.ttf",
    ]:
        if os.path.exists(font_path):
            try:
                fm.fontManager.addfont(font_path)
            except Exception:
                pass

    matplotlib.rcParams["font.sans-serif"] = [
        "Microsoft JhengHei",
        "Microsoft YaHei",
        "Heiti TC",
        "Noto Sans CJK TC",
        "Noto Sans CJK JP",
        "PingFang TC",
        "Arial Unicode MS",
        "DejaVu Sans",
    ]
    matplotlib.rcParams["axes.unicode_minus"] = False

def main():
    setup_matplotlib()

    csv_ollama = "/home/kin/AI_Home_agent/ollama_test/20260623_233954_ollama_test/20260623_233954_summary.csv"
    csv_hermes = "/home/kin/AI_Home_agent/hermes_test/20260625_150228_hermes_test_mac/20260625_150228_summary.csv"
    csv_dify   = "/home/kin/AI_Home_agent/dify_test/20260630_104732_dify_test/20260630_104732_summary.csv"

    # 確保檔案存在
    for name, path in [("Ollama", csv_ollama), ("Hermes", csv_hermes), ("Dify", csv_dify)]:
        if not os.path.exists(path):
            print(f"Error: {name} CSV not found at {path}!")
            sys.exit(1)

    print("讀取 CSV 資料...")
    df_ollama = pd.read_csv(csv_ollama)
    df_hermes = pd.read_csv(csv_hermes)
    df_dify   = pd.read_csv(csv_dify)

    # 模型對照定義 (已移除 deepseek-r1 和 glm4:9b)
    models_map = [
        ("gemma4:e2b", "gemma4:e2b", "gemma4:e2b", "gemma4:e2b"),
        ("gemma4:e4b", "gemma4:e4b", "gemma4:e4b", "gemma4:e4b"),
        ("qwen3:4b", "qwen3:4b", "qwen3:4b-64k", None),
        ("qwen2.5:7b", "qwen2.5:7b", "qwen2.5:7b-64k", "qwen2.5:7b-64k"),
        ("qwen3:8b", "qwen3:8b", "qwen3:8b-64k", "qwen3:8b-64k"),
        ("qwen3:14b", "qwen3:14b", "qwen3:14b-64k", "qwen3:14b-64k")
    ]

    model_labels = []
    
    ollama_times = []
    ollama_accs = []
    ollama_colors = []

    hermes_times = []
    hermes_accs = []
    hermes_colors = []

    dify_times = []
    dify_accs = []
    dify_colors = []

    for display_name, m_ollama, m_hermes, m_dify in models_map:
        # 1. Ollama
        sub_ol = df_ollama[(df_ollama['model'] == m_ollama)]
        profiles = sub_ol['profile'].unique().tolist()
        prof = "Optimized" if "Optimized" in profiles else (profiles[0] if profiles else None)
        
        if prof:
            sub_ol = sub_ol[sub_ol['profile'] == prof]
            first_case = sub_ol['case'].iloc[0] if len(sub_ol) > 0 else None
            
            calc_runs = []
            for _, row in sub_ol.iterrows():
                if row['case'] == first_case and row['run'] == 1:
                    continue
                calc_runs.append(row)
            
            calc_df = pd.DataFrame(calc_runs)
            if len(calc_df) > 0:
                total_n = len(calc_df)
                correct_n = sum(calc_df['correct'].astype(str).str.lower() == 'true')
                acc_ol = (correct_n / total_n) * 100
                
                warm_df = calc_df[calc_df['cold_start'].astype(str).str.lower() != 'true']
                t_ol = warm_df['total_duration_s'].mean() if len(warm_df) > 0 else 0.0
            else:
                acc_ol, t_ol = 0.0, 0.0
        else:
            acc_ol, t_ol = 0.0, 0.0

        # 2. Hermes Mac
        sub_he = df_hermes[df_hermes['model'] == m_hermes]
        warm_df_he = sub_he[sub_he['is_cold'].astype(str).str.lower() != 'true']
        
        if len(warm_df_he) > 0:
            total_n = len(warm_df_he)
            correct_n = sum(warm_df_he['correct'].astype(str).str.lower() == 'true')
            acc_he = (correct_n / total_n) * 100
            t_he = warm_df_he['total_duration_s'].mean()
        else:
            acc_he, t_he = 0.0, 0.0

        # 3. Dify
        if m_dify:
            sub_df = df_dify[(df_dify['model'] == m_dify) & (df_dify['backend'] == 'Dify')]
            warm_df_df = sub_df[sub_df['cold_start'].astype(str).str.lower() != 'true']
            if len(warm_df_df) > 0:
                total_n = len(warm_df_df)
                correct_n = sum(warm_df_df['correct'].astype(str).str.lower() == 'true')
                acc_df = (correct_n / total_n) * 100
                t_df = warm_df_df['total_duration_s'].mean()
            else:
                acc_df, t_df = 0.0, 0.0
        else:
            acc_df, t_df = np.nan, np.nan

        # 僅保留準確率在 80%~100% 之間（排除 qwen3:4b）
        if acc_ol >= 80.0 and acc_he >= 80.0:
            model_labels.append(display_name)
            
            ollama_times.append(t_ol)
            ollama_accs.append(acc_ol)
            ollama_colors.append(ACC_BAND_COLORS[_acc_band(acc_ol)])
            
            hermes_times.append(t_he)
            hermes_accs.append(acc_he)
            hermes_colors.append(ACC_BAND_COLORS[_acc_band(acc_he)])
            
            dify_times.append(t_df)
            dify_accs.append(acc_df)
            dify_colors.append(ACC_BAND_COLORS[_acc_band(acc_df)] if not np.isnan(acc_df) else '#cccccc')

    # 開始繪製
    fig, ax1 = plt.subplots(figsize=(15, 8.5))
    x = np.arange(len(model_labels))
    width = 0.26 # 三個 bar 並排

    # 1. 繪製時間柱狀圖 (Grouped Bar Chart)
    # Ollama: alpha=0.5, no hatch (左邊)
    rects_ollama = ax1.bar(
        x - width, ollama_times, width, 
        color=ollama_colors, alpha=0.5, 
        edgecolor='black', linewidth=0.8,
        label='Ollama 測試 (20260623)'
    )
    
    # Dify: alpha=0.9, hatch='\\' (中間)
    rects_dify = ax1.bar(
        x, dify_times, width, 
        color=dify_colors, alpha=0.9, 
        edgecolor='black', linewidth=0.8, hatch='\\\\',
        label='Dify 測試 (20260630)'
    )

    # Hermes Mac: alpha=0.8, hatch='//' (右邊)
    rects_hermes = ax1.bar(
        x + width, hermes_times, width, 
        color=hermes_colors, alpha=0.8, 
        edgecolor='black', linewidth=0.8, hatch='//',
        label='Hermes Mac 測試 (20260625)'
    )

    ax1.set_ylabel('平均端到端流程時間 (秒) - 越低越快', fontsize=12, fontweight='bold', color='#333333')
    ax1.set_ylim(0, 36)
    ax1.set_title('智慧家庭指令解析對比：Ollama 測試 vs Dify 工作流 vs Hermes Mac 測試\n[5個主要模型對比]', fontsize=14, fontweight='bold', pad=15)
    ax1.set_xticks(x)
    ax1.set_xticklabels(model_labels, rotation=20, ha="right", fontsize=10, fontweight='bold')
    ax1.grid(axis='y', linestyle='--', alpha=0.3)

    # 標記時間數值與名稱於柱狀圖上方
    def autolabel(rects, prefix_label):
        for rect in rects:
            height = rect.get_height()
            if not np.isnan(height) and height > 0:
                time_str = f'{height:.2f}s' if height < 1.0 else f'{height:.1f}s'
                label_str = f"{prefix_label}\n{time_str}"
                ax1.annotate(label_str,
                            xy=(rect.get_x() + rect.get_width() / 2, height),
                            xytext=(0, 3),
                            textcoords="offset points",
                            ha='center', va='bottom', fontsize=7.5, fontweight='bold')

    autolabel(rects_ollama, "Ollama")
    autolabel(rects_dify, "Dify")
    autolabel(rects_hermes, "Hermes")

    # 2. 建立右軸繪製準確率折線 (Line + Scatter)
    ax2 = ax1.twinx()
    ax2.set_ylabel('準確率 (%) - 越高越好', fontsize=12, fontweight='bold', color='#333333')
    ax2.set_ylim(0, 120)

    # 繪製折線
    ax2.plot(x, ollama_accs, color='#999999', linestyle='--', linewidth=1.5, zorder=1)
    
    # Dify 折線：過濾 nan 以免斷線
    dify_x = [i for i, val in enumerate(dify_accs) if not np.isnan(val)]
    dify_y = [val for val in dify_accs if not np.isnan(val)]
    ax2.plot(dify_x, dify_y, color='#666666', linestyle='-.', linewidth=1.5, zorder=1)

    ax2.plot(x, hermes_accs, color='#444444', linestyle='-', linewidth=1.5, zorder=1)

    # 繪製散點 (標記顏色依準確率級距)
    ax2.scatter(x, ollama_accs, color=ollama_colors, marker='o', s=70, zorder=2, edgecolors="black", linewidths=0.8)
    dify_colors_clean = [c for c, val in zip(dify_colors, dify_accs) if not np.isnan(val)]
    ax2.scatter(dify_x, dify_y, color=dify_colors_clean, marker='^', s=85, zorder=2, edgecolors="black", linewidths=0.8)
    ax2.scatter(x, hermes_accs, color=hermes_colors, marker='s', s=70, zorder=2, edgecolors="black", linewidths=0.8)

    # 標記準確率數值，避免重疊
    for i in range(len(model_labels)):
        val_o = ollama_accs[i]
        val_h = hermes_accs[i]
        val_d = dify_accs[i]
        
        # Ollama / Dify
        if not np.isnan(val_o):
            if val_o == val_d:
                ax2.annotate(f'O,D: {fmt_acc(val_o)}', (i, val_o), textcoords="offset points", 
                             xytext=(-18, -14), ha='center', fontsize=8, color='#444444', fontweight='bold')
            else:
                ax2.annotate(f'O: {fmt_acc(val_o)}', (i, val_o), textcoords="offset points", 
                             xytext=(-16, -12), ha='center', fontsize=8, color='#555555', fontweight='bold')
        
        # Hermes
        if not np.isnan(val_h):
            ax2.annotate(f'H: {fmt_acc(val_h)}', (i, val_h), textcoords="offset points", 
                         xytext=(18, 10), ha='center', fontsize=8, color='#111111', fontweight='bold')
                         
        # Dify (若不等於 Ollama 且存在)
        if not np.isnan(val_d) and val_o != val_d:
            ax2.annotate(f'D: {fmt_acc(val_d)}', (i, val_d), textcoords="offset points", 
                         xytext=(0, -15) if val_d < val_h else (0, 10), ha='center', fontsize=8, color='#222222', fontweight='bold')

    # 3. 建立圖例 (Legend)
    # 準確率級距圖例
    band_handles = [Patch(facecolor=c, edgecolor='black', label=b) for b, c in ACC_BAND_COLORS.items()]
    legend_band = ax1.legend(handles=band_handles, title="準確率級距", loc="upper left", framealpha=0.9, fontsize=9)
    ax1.add_artist(legend_band)

    # 折線與測試標記圖例 (照 Ollama, Dify, Hermes 順序，移至 upper center 以免擋到圖)
    line_handles = [
        Line2D([0], [0], color="#999999", linestyle="--", marker="o", markersize=7, label="Ollama (20260623) 準確率"),
        Line2D([0], [0], color="#666666", linestyle="-.", marker="^", markersize=7, label="Dify (20260630) 準確率"),
        Line2D([0], [0], color="#444444", linestyle="-", marker="s", markersize=7, label="Hermes Mac (20260625) 準確率")
    ]
    ax1.legend(handles=line_handles, loc="upper center", framealpha=0.9, fontsize=9)

    # 4. 加入 Remark 說明於圖表底部 (重新排版)
    remark_text = (
        "備註說明 (Remark):\n"
        "  • Ollama  : 底層模型 API 直接呼叫進行單次推理 (基準線)\n"
        "  • Dify    : Dify 工作流 (Workflow) 編排層，內部呼叫 Ollama 推理\n"
        "  • Hermes  : 基於 Ollama 的 AI 代理 (Agent) 框架，執行完整工具呼叫與自動化推理迴圈 (含 state loops)\n"
        "  • 註：本對比圖表已依要求移除了 glm4:9b 及 Deepseek-R1 模型的測試數據"
    )
    fig.text(0.08, 0.02, remark_text, fontsize=9, color='#444444', ha='left', va='bottom', multialignment='left')

    plt.tight_layout(rect=[0, 0.09, 1, 0.96])

    # 存檔路徑
    out_root = "/home/kin/AI_Home_agent/compare_ollama_vs_hermes_mac.png"
    out_folder = "/home/kin/AI_Home_agent/hermes_test/20260625_150228_hermes_test_mac/20260625_150228_chart_ALL_overview_compare_ollama.png"

    plt.savefig(out_root, dpi=150)
    plt.savefig(out_folder, dpi=150)
    plt.close()

    print(f"成功產出對比圖表：")
    print(f"  - {out_root}")
    print(f"  - {out_folder}")

if __name__ == "__main__":
    main()
