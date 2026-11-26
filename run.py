import argparse
from src.evaluator import run_suite
from src.bias_tests import run_probes
from src.ab_compare import compare
p=argparse.ArgumentParser(); p.add_argument("command",choices=["suite","bias","ab"]); p.add_argument("--suite",default="data/test_suite.json"); args=p.parse_args()
if args.command=="suite": run_suite(args.suite)
elif args.command=="bias": run_probes()
else: compare()
