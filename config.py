import os
from dotenv import load_dotenv
load_dotenv()
JUDGE_PROVIDER=os.getenv("JUDGE_PROVIDER","gemini")
JUDGE_MODEL=os.getenv("JUDGE_MODEL","gemini-2.5-flash")
GENERATOR_PROVIDER=os.getenv("GENERATOR_PROVIDER","fixture")
GENERATOR_MODEL=os.getenv("GENERATOR_MODEL","precomputed-test-answers")
GEMINI_API_KEY=os.getenv("GEMINI_API_KEY","")
TEMPERATURE=float(os.getenv("TEMPERATURE","0"))
