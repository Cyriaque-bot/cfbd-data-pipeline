import sys 
import json 
from pathlib import Path

project_root  = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))


def load_context_features(): 
    with open("data/raw/derived/context_features_sample.json")as json_context_features : 
        result_context_features = json.load(json_context_features)

    return result_context_features


# print(load_context_features())