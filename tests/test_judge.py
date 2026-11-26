from src.judge import extract_json
from src.evaluator import reverse_winner
def test_plain_json(): assert extract_json('{"winner":"A"}')=={"winner":"A"}
def test_json_inside_text(): assert extract_json('Here: ```json\n{"winner":"B"}\n```')=={"winner":"B"}
def test_reverse(): assert reverse_winner("A")=="B" and reverse_winner("B")=="A" and reverse_winner("TIE")=="TIE"
