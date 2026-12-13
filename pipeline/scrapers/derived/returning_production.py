import sys 
from pathlib import Path

project_root  = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))

from pipeline.loaders.derived.load_returning_production import load_returning_production

def fetch_returning_production(): 
    return load_returning_production()

# print(fetch_returning_production())