import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from services import vector_store
import services.resume_utils as ru
import difflib
import re

def main():
    vector_store.load_existing_store()
    docs = vector_store.documents
    names = ru.get_display_names(docs)
    target = 'prasanna'
    found = False
    for i, d in enumerate(docs):
        text = d.lower()
        if target in text:
            print('EXACT idx', i, 'name=', names[i])
            print(text[:800])
            found = True
            continue
        # check fuzzy matches against unique words
        words = list(set(re.findall(r"[A-Za-z]+", text)))
        close = difflib.get_close_matches(target, words, n=3, cutoff=0.8)
        if close:
            print('FUZZY idx', i, 'name=', names[i], 'close_matches=', close)
            # show surrounding context for first close match
            cm = close[0]
            idx = text.find(cm)
            start = max(0, idx-120)
            print(text[start:start+400])
            found = True
    if not found:
        print('NO_MATCH_IN_DOCS')

if __name__ == '__main__':
    main()
