import sys
from pathlib import Path

# Ensure project root is on sys.path when running as a script
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from query import answer

q = "When will Mekapothula Ashok Reddy complete his B.Tech in Artificial Intelligence & Data Science?"
print('Question:', q)
resp = answer(q, only_answer=True)
print('\nLLM Response:\n')
print(resp)
