import json, re, time
from google import genai
from google.genai import types
from config import GEMINI_API_KEY, JUDGE_PROVIDER, JUDGE_MODEL, TEMPERATURE
from src.prompts import build_prompt
from src.schemas import PairwiseVerdict
def extract_json(text):
    try: return json.loads(text)
    except json.JSONDecodeError:
        m=re.search(r"\{.*\}",text,flags=re.DOTALL)
        if not m: raise ValueError("No JSON object found in judge response")
        return json.loads(m.group(0))
class GeminiJudge:
    def __init__(self):
        if JUDGE_PROVIDER!="gemini": raise ValueError(f"Unsupported judge provider: {JUDGE_PROVIDER}")
        if not GEMINI_API_KEY or GEMINI_API_KEY=="PASTE_YOUR_KEY_HERE": raise RuntimeError("Add GEMINI_API_KEY to .env")
        self.client=genai.Client(api_key=GEMINI_API_KEY)
    def judge(self,case,a,b,prompt_variant="baseline"):
        prompt=build_prompt(case,a,b,prompt_variant); start=time.perf_counter()
        response=self.client.models.generate_content(
            model=JUDGE_MODEL, contents=prompt,
            config=types.GenerateContentConfig(temperature=TEMPERATURE,response_mime_type="application/json",response_schema=PairwiseVerdict))
        elapsed=round((time.perf_counter()-start)*1000,2); raw=response.text or ""
        verdict=PairwiseVerdict.model_validate(extract_json(raw)).model_dump()
        usage=getattr(response,"usage_metadata",None)
        tokens={"input_tokens":getattr(usage,"prompt_token_count",None) if usage else None,"output_tokens":getattr(usage,"candidates_token_count",None) if usage else None}
        return verdict,prompt,raw,elapsed,tokens
