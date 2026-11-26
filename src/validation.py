
import json
from pathlib import Path

GOLD_LABELS = {
    "Q001": "B",
    "Q002": "A",
    "Q003": "A",
}

report_path = Path("results/evaluation_report.json")

with report_path.open("r", encoding="utf-8") as f:
    report = json.load(f)

total = 0
correct = 0

for case in report["results"]:
    test_id = case["test_id"]
    gold = GOLD_LABELS[test_id]

    for order_name, predicted in [
        ("original", case["winner_order_1"]),
        ("swapped", case["winner_order_2_normalized"]),
    ]:
        match = predicted == gold
        correct += int(match)
        total += 1

        print(
            f"{test_id} | {order_name} | "
            f"gold={gold} | predicted={predicted} | "
            f"match={match}"
        )

print(f"\nGold agreement: {correct}/{total}")
print(f"Agreement rate: {correct / total:.2%}")



import json
from pathlib import Path
from collections import defaultdict

    
from src.judge import GeminiJudge

GOLD_LABELS = {
    "Q001": "B",
    "Q002": "A",
    "Q003": "A",
}

with open("data/test_suite.json", encoding="utf-8") as f:
    suite = json.load(f)

with open("results/evaluation_report.json", encoding="utf-8") as f:
    report = json.load(f)

# 1. Gold-label agreement
correct = 0
total = 0

for case in report["results"]:
    gold = GOLD_LABELS[case["test_id"]]

    for order, predicted in [
        ("original", case["winner_order_1"]),
        ("swapped", case["winner_order_2_normalized"]),
    ]:
        match = predicted == gold
        correct += int(match)
        total += 1
        print(
            f"{case['test_id']} {order}: "
            f"gold={gold}, predicted={predicted}, match={match}"
        )

print(f"\nGold agreement: {correct}/{total} = {correct/total:.2%}")

# 2. Test-retest consistency
judge = GeminiJudge()
consistency = defaultdict(list)

for case in suite:
    for run in range(2):
        verdict, *_ = judge.judge(
            case,
            case["model_a_output"],
            case["model_b_output"]
        )
        
        consistency[case["test_id"]].append(verdict["winner"])

print("\nTest-retest results:")
same = 0

for test_id, winners in consistency.items():
    stable = winners[0] == winners[1]
    same += int(stable)
    print(f"{test_id}: {winners} | stable={stable}")

print(f"\nTest-retest consistency: {same}/{len(consistency)}")
