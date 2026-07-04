#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
比較 Ollama 測試 (20260623_233954) 與 Hermes Mac 測試 (20260625_150228) 
只保留「時間長條 (顏色=準確率級距) + 準確率折線」的整合圖，且只顯示該 8 個模型。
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

# 準確率級距顏色對照
ACC_BAND_COLORS = OrderedDict([
    ("100%",   "#2e9e4f"),  # 綠：滿分
    ("80~99%", "#4C72B0"),  # 藍：良好
    ("60~80%", "#e0a93b"),  # 橘：普通
    ("<60%",   "#C44E52"),  # 紅：差
])

def _acc_band(acc_pct):
    if acc_pct >= 100:
        return "100%"
    if acc_pct >= 80:
        return "80~99%"
    if acc_pct >= 60:
        return "60~80%"
    return "<60%"

def setup_matplotlib():
    sys_plat = platform.system()
    if sys_plat == "Windows":
        plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei', 'Arial']
    elif sys_plat == "Darwin":
        plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'Helvetica']
    else:
        plt.rcParams['font.sans-serif'] = ['Noto Sans CJK JP', 'DejaVu Sans']
    plt.rcParams['axes.unicode_minus'] = False

def main():
    setup_matplotlib()

    csv_ollama = "/mnt/c/Users/Kin/Desktop/Work/Notepad++/AI_Home/20260623_233954_ollama_test/20260623_233954_summary.csv"
    csv_hermes = "/mnt/c/Users/Kin/Desktop/Work/Notepad++/AI_Home/20260625_150228_hermes_test_mac/20260625_150228_summary.csv"

    # 確保檔案存在
    if not os.path.exists(csv_ollama):
        print(f"Error: {csv_ollama} not found!")
        sys.exit(1)
    if not os.path.exists(csv_hermes):
        print(f"Error: {csv_hermes} not found!")
        sys.exit(1)

    print("讀取 CSV 資料...")
    df_ollama = pd.read_csv(csv_ollama)
    df_hermes = pd.read_csv(csv_hermes)

    # 8 個對比模型定義
    models_map = [
        ("gemma4:e2b", "gemma4:e2b", "gemma4:e2b"),
        ("gemma4:e4b", "gemma4:e4b", "gemma4:e4b"),
        ("qwen3:4b", "qwen3:4b", "qwen3:4b-64k"),
        ("qwen2.5:7b", "qwen2.5:7b", "qwen2.5:7b-64k"),
        ("qwen3:8b", "qwen3:8b", "qwen3:8b-64k"),
        ("glm4:9b", "glm4:9b", "glm4:9b"),
        ("deepseek-r1:14b", "deepseek-r1:14b", "deepseek-r1:14b"),
        ("qwen3:14b", "qwen3:14b", "qwen3:14b-64k")
    ]

    ollama_times = []
    ollama_accs = []
    ollama_colors = []

    hermes_times = []
    hermes_accs = []
    hermes_colors = []

    model_labels = []

    # 計算 Ollama 的數據
    for display_name, m_ollama, m_hermes in models_map:
        model_labels.append(display_name)
        
        # Ollama
        sub_ol = df_ollama[(df_ollama['model'] == m_ollama)]
        # 尋找 best profile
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
                acc = (correct_n / total_n) * 100
                
                warm_df = calc_df[calc_df['cold_start'].astype(str).str.lower() != 'true']
                t_avg = warm_df['total_duration_s'].mean() if len(warm_df) > 0 else 0.0
            else:
                acc, t_avg = 0.0, 0.0
        else:
            acc, t_avg = 0.0, 0.0
            
        ollama_times.append(t_avg)
        ollama_accs.append(acc)
        ollama_colors.append(ACC_BAND_COLORS[_acc_band(acc)])

        # Hermes Mac
        sub_he = df_hermes[df_hermes['model'] == m_hermes]
        warm_df_he = sub_he[sub_he['is_cold'].astype(str).str.lower() != 'true']
        
        if len(warm_df_he) > 0:
            total_n = len(warm_df_he)
            correct_n = sum(warm_df_he['correct'].astype(str).str.lower() == 'true')
            acc_he = (correct_n / total_n) * 100
            t_avg_he = warm_df_he['total_duration_s'].mean()
        else:
            acc_he, t_avg_he = 0.0, 0.0
            
        hermes_times.append(t_avg_he)
        hermes_accs.append(acc_he)
        hermes_colors.append(ACC_BAND_COLORS[_acc_band(acc_he)])

    # 開始繪製
    fig, ax1 = plt.subplots(figsize=(14, 8))
    x = np.arange(len(model_labels))
    width = 0.35

    # 1. 繪製時間柱狀圖 (Grouped Bar Chart)
    rects_ollama = ax1.bar(
        x - width/2, ollama_times, width, 
        color=ollama_colors, alpha=0.6, 
        edgecolor='black', linewidth=0.8,
        label='Ollama 測試 (20260623)'
    )
    
    rects_hermes = ax1.bar(
        x + width/2, hermes_times, width, 
        color=hermes_colors, alpha=0.9, 
        edgecolor='black', linewidth=0.8, hatch='//',
        label='Hermes Mac 測試 (20260625)'
    )

    ax1.set_ylabel('平均端到端流程時間 (秒) - 越低越快', fontsize=12, fontweight='bold', color='#333333')
    ax1.set_title('智慧家庭指令解析對比：Ollama 測試 (20260623) vs Hermes Mac 測試 (20260625)\n[8個主要模型對比]', fontsize=14, fontweight='bold', pad=15)
    ax1.set_xticks(x)
    ax1.set_xticklabels(model_labels, rotation=30, ha="right", fontsize=10, fontweight='bold')
    ax1.grid(axis='y', linestyle='--', alpha=0.3)

    # 標記時間數值於柱狀圖上方
    def autolabel(rects):
        for rect in rects:
            height = rect.get_height()
            if height > 0:
                label_str = f'{height:.2f}s' if height < 1.0 else f'{height:.1f}s'
                ax1.annotate(label_str,
                            xy=(rect.get_x() + rect.get_width() / 2, height),
                            xytext=(0, 3),
                            textcoords="offset points",
                            ha='center', va='bottom', fontsize=8.5, fontweight='bold')

    autolabel(rects_ollama)
    autolabel(rects_hermes)

    # 2. 建立右軸繪製準確率折線 (Line + Scatter)
    ax2 = ax1.twinx()
    ax2.set_ylabel('準確率 (%) - 越高越好', fontsize=12, fontweight='bold', color='#333333')
    ax2.set_ylim(0, 105)

    # 繪製折線
    ax2.plot(x, ollama_accs, color='#999999', linestyle='--', linewidth=1.5, zorder=1)
    ax2.plot(x, hermes_accs, color='#444444', linestyle='-', linewidth=1.5, zorder=1)

    # 繪製散點 (標記顏色依準確率級距)
    ax2.scatter(x, ollama_accs, color=ollama_colors, marker='o', s=70, zorder=2, edgecolors="black", linewidths=0.8)
    ax2.scatter(x, hermes_accs, color=hermes_colors, marker='s', s=70, zorder=2, edgecolors="black", linewidths=0.8)

    # 標記準確率數值於點的旁邊
    for i, (val_o, val_h) in enumerate(zip(ollama_accs, hermes_accs)):
        ax2.annotate(f'{val_o:.1f}%', (i, val_o), textcoords="offset points", xytext=(-12, -12), ha='center', fontsize=9, color='#666666', fontweight='bold')
        ax2.annotate(f'{val_h:.1f}%', (i, val_h), textcoords="offset points", xytext=(12, 8), ha='center', fontsize=9, color='#111111', fontweight='bold')

    # 3. 建立圖例 (Legend)
    # 準確率級距圖例
    band_handles = [Patch(facecolor=c, edgecolor='black', label=b) for b, c in ACC_BAND_COLORS.items()]
    legend_band = ax1.legend(handles=band_handles, title="準確率級距", loc="upper left", framealpha=0.9, fontsize=9)
    # 將準確率級距圖例鎖定在圖上，避免被後面覆蓋
    ax1.add_artist(legend_band)

    # 測試組別圖例
    run_handles = [
        Patch(facecolor="#888888", alpha=0.6, edgecolor="black", label="Ollama (20260623_233954)"),
        Patch(facecolor="#888888", alpha=0.9, edgecolor="black", hatch="//", label="Hermes Mac (20260625_150228)")
    ]
    # 折線圖例
    line_handles = [
        Line2D([0], [0], color="#999999", linestyle="--", marker="o", markersize=7, label="Ollama 準確率折線"),
        Line2D([0], [0], color="#444444", linestyle="-", marker="s", markersize=7, label="Hermes Mac 準確率折線")
    ]
    ax1.legend(handles=run_handles + line_handles, loc="upper right", framealpha=0.9, fontsize=9)

    plt.tight_layout()

    # 存檔路徑
    out_root = "/mnt/c/Users/Kin/Desktop/Work/Notepad++/AI_Home/compare_ollama_vs_hermes_mac.png"
    out_folder = "/mnt/c/Users/Kin/Desktop/Work/Notepad++/AI_Home/20260625_150228_hermes_test_mac/20260625_150228_chart_ALL_overview_compare_ollama.png"

    plt.savefig(out_root, dpi=150)
    plt.savefig(out_folder, dpi=150)
    plt.close()

    print(f"成功產出對比圖表：")
    print(f"  - {out_root}")
    print(f"  - {out_folder}")

if __name__ == "__main__":
    main()

