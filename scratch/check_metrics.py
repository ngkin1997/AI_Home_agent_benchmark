import os
import pandas as pd

def _acc_band(acc_pct):
    if acc_pct >= 100.0: return "100%"
    elif acc_pct >= 80.0: return "80~99%"
    elif acc_pct >= 60.0: return "60~79%"
    else: return "<60%"

csv_ollama = "/home/kin/AI_Home_agent/ollama_test/20260623_233954_ollama_test/20260623_233954_summary.csv"
csv_hermes = "/home/kin/AI_Home_agent/hermes_test/20260625_150228_hermes_test_mac/20260625_150228_summary.csv"
csv_dify = "/home/kin/AI_Home_agent/dify_test/20260630_104732_dify_test/20260630_104732_summary.csv"

df_ollama = pd.read_csv(csv_ollama)
df_hermes = pd.read_csv(csv_hermes)
df_dify = pd.read_csv(csv_dify)

models_map = [
    ("gemma4:e2b", "gemma4:e2b", "gemma4:e2b", "gemma4:e2b"),
    ("gemma4:e4b", "gemma4:e4b", "gemma4:e4b", "gemma4:e4b"),
    ("qwen3:4b", "qwen3:4b", "qwen3:4b-64k", None), # Wait, does dify have qwen3:4b?
    ("qwen2.5:7b", "qwen2.5:7b", "qwen2.5:7b-64k", "qwen2.5:7b-64k"),
    ("qwen3:8b", "qwen3:8b", "qwen3:8b-64k", "qwen3:8b-64k"),
    ("glm4:9b", "glm4:9b", "glm4:9b", None),
    ("deepseek-r1:14b", "deepseek-r1:14b", "deepseek-r1:14b", "deepseek-r1:14b"),
    ("qwen3:14b", "qwen3:14b", "qwen3:14b-64k", "qwen3:14b-64k")
]

print("Model, Backend, Acc, Avg Latency (Warm)")
print("-" * 50)

for display_name, m_ol, m_he, m_df in models_map:
    # Ollama
    sub_ol = df_ollama[df_ollama['model'] == m_ol]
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
            acc_ol = (sum(calc_df['correct'].astype(str).str.lower() == 'true') / len(calc_df)) * 100
            warm_df = calc_df[calc_df['cold_start'].astype(str).str.lower() != 'true']
            t_ol = warm_df['total_duration_s'].mean() if len(warm_df) > 0 else 0.0
        else:
            acc_ol, t_ol = 0.0, 0.0
    else:
        acc_ol, t_ol = 0.0, 0.0

    # Hermes
    sub_he = df_hermes[df_hermes['model'] == m_he]
    warm_he = sub_he[sub_he['is_cold'].astype(str).str.lower() != 'true']
    if len(warm_he) > 0:
        acc_he = (sum(warm_he['correct'].astype(str).str.lower() == 'true') / len(warm_he)) * 100
        t_he = warm_he['total_duration_s'].mean()
    else:
        acc_he, t_he = 0.0, 0.0

    # Dify
    acc_df, t_df = 0.0, 0.0
    if m_df:
        sub_df = df_dify[(df_dify['model'] == m_df) & (df_dify['backend'] == 'Dify')]
        warm_df = sub_df[sub_df['cold_start'].astype(str).str.lower() != 'true']
        if len(warm_df) > 0:
            acc_df = (sum(warm_df['correct'].astype(str).str.lower() == 'true') / len(warm_df)) * 100
            t_df = warm_df['total_duration_s'].mean()
            
    print(f"{display_name:20} | Ollama: Acc={acc_ol:6.1f}%, Lat={t_ol:5.2f}s | Hermes: Acc={acc_he:6.1f}%, Lat={t_he:5.2f}s | Dify: Acc={acc_df:6.1f}%, Lat={t_df:5.2f}s")
