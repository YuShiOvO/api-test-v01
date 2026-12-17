import yaml
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"

def load_cases(filename):
    with open(DATA_DIR/filename, encoding='utf-8') as f:
        return yaml.safe_load(f)