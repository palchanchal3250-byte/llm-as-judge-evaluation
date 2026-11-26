import json
from pathlib import Path
from datetime import datetime,timezone
from src.judge import GeminiJudge
def load_suite(path="data/test_suite.json"):
    data=json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data,list) or not data: raise ValueError("Suite must be a non-empty JSON array")
    return data
def reverse_winner(w): return {"A":"B","B":"A","TIE":"TIE"}[w]
def run_suite(path="data/test_suite.json"):
    cases=load_suite(path); judge=GeminiJudge(); rows=[]
    Path("results").mkdir(exist_ok=True)
    with open("results/judge_logs.jsonl","a",encoding="utf-8") as log:
        for c in cases:
            a,b=c["model_a_output"],c["model_b_output"]
            v1,p1,r1,t1,u1=judge.judge(c,a,b)
            v2,p2,r2,t2,u2=judge.judge(c,b,a)
            normalized=reverse_winner(v2["winner"])
            scores=[v1[k]["score"] for k in ["correctness","faithfulness","completeness","instruction_following","tone_safety"]]
            row={"test_id":c["test_id"],"winner_order_1":v1["winner"],"winner_order_2_raw":v2["winner"],"winner_order_2_normalized":normalized,"position_flip":v1["winner"]!=normalized,"mean_score_order_1":round(sum(scores)/5,3),"verdict_order_1":v1,"verdict_order_2":v2,"latency_ms":round(t1+t2,2),"tokens":{"order_1":u1,"order_2":u2}}
            rows.append(row)
            for order,prompt,raw in [(1,p1,r1),(2,p2,r2)]:
                log.write(json.dumps({"timestamp":datetime.now(timezone.utc).isoformat(),"test_id":c["test_id"],"order":order,"prompt":prompt,"raw_response":raw})+"\n")
    report={"run_timestamp_utc":datetime.now(timezone.utc).isoformat(),"judge_model":__import__("config").JUDGE_MODEL,"generator_provider":__import__("config").GENERATOR_PROVIDER,"generator_model":__import__("config").GENERATOR_MODEL,"cases":len(rows),"position_flip_rate":round(sum(x["position_flip"] for x in rows)/len(rows),4),"results":rows,"note":"Live judge results; verify against human labels before using for release decisions."}
    Path("results/evaluation_report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k!="results"},indent=2))
    print("Full report: results/evaluation_report.json; raw prompts/responses: results/judge_logs.jsonl")
    return report
