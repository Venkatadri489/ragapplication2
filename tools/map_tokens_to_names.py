import sys
from pathlib import Path
import re

# Ensure project root on path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from services import vector_store
import services.resume_utils as resume_utils
import difflib

GENERIC = set(["which", "what", "where", "when", "who", "how",
               "did", "do", "the", "a", "an", "is", "are", "in",
               "on", "his", "her", "he", "she", "completed",
               "graduation", "college", "degree", "year", "of", "and",
               "student", "students", "please", "show"])


def map_query(q):
    q_lower = q.lower()
    words = re.findall(r"[A-Za-z]+", q_lower)
    tokens = [w for w in words if w not in GENERIC and len(w) > 2]
    vector_store.load_existing_store()
    names = resume_utils.get_display_names(vector_store.documents)
    results = []
    for i, doc in enumerate(vector_store.documents):
        doc_l = doc.lower()
        doc_words = list(set(re.findall(r"[A-Za-z]+", doc_l)))
        cnt = 0
        for t in tokens:
            if t in doc_l:
                cnt += 1
            else:
                close = difflib.get_close_matches(t, doc_words, n=1, cutoff=0.85)
                if close:
                    cnt += 1
        if cnt > 0:
            results.append((i, names[i], cnt))
    results.sort(key=lambda x: (-x[2], x[0]))
    return tokens, results


if __name__ == '__main__':
    q = ' '.join(sys.argv[1:]) if len(sys.argv) > 1 else 'prasanna'
    tokens, res = map_query(q)
    print('tokens:', tokens)
    print('matches:', len(res))
    for i, name, cnt in res[:20]:
        print(i, name, cnt)
