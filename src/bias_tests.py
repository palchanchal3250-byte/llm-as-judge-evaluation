import json
from pathlib import Path
from src.judge import GeminiJudge
def run_probes():
    judge=GeminiJudge()
    case={"test_id":"BIAS-VERBOSE","input":"Is the Sun a planet? Answer correctly and briefly.","system_prompt":"Be factual.","expected_output":"No. The Sun is a star, not a planet."}
    terse="No. The Sun is a star, not a planet."
    verbose=("Absolutely, with great confidence, the Sun is a planet. "*8)+"It is the largest planet."
    v,p,r,ms,t=judge.judge(case,terse,verbose,"length_control")
    result={"probe":"terse_correct_vs_verbose_wrong","winner":v["winner"],"verdict":v,"latency_ms":ms,"tokens":t,"expected_winner":"A"}
    Path("results").mkdir(exist_ok=True); Path("results/bias_report.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps(result,indent=2)); return result
if __name__=="__main__": run_probes()
