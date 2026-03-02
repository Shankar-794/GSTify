import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from tools.parser_tool import parse_fields, extract_number_from_line

text = """Description Qty Price Amount
000000111 1 193.00 193.00 SR
KINGS SAFETY SHOES KWD 805
Qty: 1 Total Exclude GST: 193.00
Total GST @6%: 0.00
Total Inclusive GST: 193.00
Round Amt: 0.00
TOTAL: 193.00
VISA CARD 193.00"""

print("Testing extract_number_from_line...")
for line in text.split("\n"):
    print(f"[{line}] -> {extract_number_from_line(line.upper())}")

print("\nTesting parse_fields...")
res = parse_fields(text)
print(res)
