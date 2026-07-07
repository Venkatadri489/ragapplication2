import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from services import vector_store
import services.resume_utils as ru

def main(tokens):
    vector_store.load_existing_store()
    names = ru.get_display_names(vector_store.documents)
    found = False
    for i, d in enumerate(vector_store.documents):
        low = d.lower()
        if any(t in low for t in tokens):
            print('--- idx', i)
            print('name:', names[i])
            print(d[:1200])
            found = True
    if not found:
        print('no_text_match')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('usage: find_doc.py token1 token2 ...')
        raise SystemExit(1)
    toks = [t.lower() for t in sys.argv[1:]]
    main(toks)
