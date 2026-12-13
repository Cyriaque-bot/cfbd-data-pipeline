import sys 
import json 
from pathlib import Path

project_root  = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))


def load_returning_production(): 
    with open("data/raw/derived/returning_production_sample.json")as json_returning_production : 
        result_returning_production = json.load(json_returning_production)

    return result_returning_production

# print(load_returning_production())