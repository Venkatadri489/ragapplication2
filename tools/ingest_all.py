import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.ingest_resume import ingest_file


def main():
    data_dir = Path(ROOT) / 'data'
    if not data_dir.exists():
        print('data_folder_missing')
        return
    pdfs = sorted([p for p in data_dir.rglob('*.pdf')])
    if not pdfs:
        print('no_pdfs_found')
        return
    for p in pdfs:
        try:
            ingest_file(str(p))
        except Exception as e:
            print('error', p.name, str(e))


if __name__ == '__main__':
    main()
