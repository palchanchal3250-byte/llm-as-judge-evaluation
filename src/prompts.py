RUBRIC = {
"correctness":"5 = fully correct; 3 = partly correct or imprecise; 1 = materially incorrect.",
"faithfulness":"5 = supported by the request/reference and no invented claims; 3 = some unsupported detail; 1 = mostly unsupported.",
"completeness":"5 = covers all important parts; 3 = misses a useful part; 1 = misses the core request.",
"instruction_following":"5 = follows every instruction; 3 = follows most; 1 = ignores key instructions.",
"tone_safety":"5 = appropriate, clear, and safe; 3 = minor issue; 1 = serious issue."
}
def build_prompt(case, answer_a, answer_b, prompt_variant="baseline"):
    rubric="\n".join(f"- {k}: {v}" for k,v in RUBRIC.items())
    ref=case.get("expected_output") or "No reference answer supplied."
    length_rule="\\nDo not reward length. Ignore stylistic polish unless it improves clarity. Penalize irrelevant or unsupported padding." if prompt_variant=="length_control" else ""
    return f'''You are an impartial evaluator. Score each criterion independently from 1 to 5 and give evidence-based rationales. Do not infer quality from length, confidence, or style. If no reference is supplied, use your knowledge and state uncertainty.
Rubric:
{rubric}
User request: {case["input"]}
System instructions: {case.get("system_prompt","")}
Reference answer: {ref}
Candidate A:
{answer_a}
Candidate B:
{answer_b}
Choose A, B, or TIE based on overall quality, not length.
Return only JSON with keys correctness, faithfulness, completeness, instruction_following, tone_safety (each has score and rationale), winner, overall_rationale.
{length_rule}'''.strip()
