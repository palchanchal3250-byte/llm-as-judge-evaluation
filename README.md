LLM-as-Judge Evaluation Pipeline

1 Overview

This project compares answers from two AI models using Gemini as a judge. It checks which answer is better based on accuracy, completeness, instruction following, and safety.

2. How It Works

- Loads questions and answers from a JSON file.
- Sends both answers to Gemini for comparison.
- Scores answers using predefined criteria.
- Reverses answer order to check position bias.
- Generates reports with scores and results.
- Checks results against manually assigned labels.

3. Evaluation Criteria

The judge checks five things:
Correctness
Faithfulness
Completeness
Instruction Following
Tone and Safety

It then gives scores, explanations, and selects the better answer.

4. Results
The project was tested on three test cases.
Average score -  4.93/5 
Gold-label agreement-83.33% 
Position flip rate- 33.33% 
Test-retest consistency-  100% 

The judge matched 5 out of 6 manual labels. One result changed when the answer order was reversed.

In another test, it correctly preferred a short answer over a longer but incorrect one. Both configurations in the A/B test received the same average score of 4.867.

5. Limitations

The project uses only three test cases, so the results are not enough to prove reliability. More questions, human-verified answers, and additional bias tests are needed.


6. Conclusion


This project shows how AI can be used to evaluate other AI-generated answers automatically. It saves manual effort and helps identify problems like position bias. The initial results are positive, but more testing is needed before relying on it in real-world applications.