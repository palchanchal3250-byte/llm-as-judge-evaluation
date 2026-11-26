import json
from pathlib import Path
from src.evaluator import load_suite
from src.judge import GeminiJudge
def compare():
    judge=GeminiJudge(); cases=load_suite(); rows=[]
    for c in cases:
        a=judge.judge(c,c["model_a_output"],c["model_b_output"],"baseline")[0]
        b=judge.judge(c,c["model_a_output"],c["model_b_output"],"length_control")[0]
        keys=["correctness","faithfulness","completeness","instruction_following","tone_safety"]
        rows.append({"test_id":c["test_id"],"config_A_winner":a["winner"],"config_B_winner":b["winner"],"config_A_mean":sum(a[k]["score"] for k in keys)/5,"config_B_mean":sum(b[k]["score"] for k in keys)/5})
    ma=sum(r["config_A_mean"] for r in rows)/len(rows); mb=sum(r["config_B_mean"] for r in rows)/len(rows)
    out={"config_A":"baseline","config_B":"length_control","config_A_mean_score":round(ma,3),"config_B_mean_score":round(mb,3),"declared_winner":"Config B" if mb>ma else ("Config A" if ma>mb else "Tie"),"per_case":rows}
    Path("results").mkdir(exist_ok=True); Path("results/ab_report.json").write_text(json.dumps(out,indent=2),encoding="utf-8"); print(json.dumps(out,indent=2)); return out
if __name__=="__main__": compare()
