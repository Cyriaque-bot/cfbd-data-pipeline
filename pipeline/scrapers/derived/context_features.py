import sys 
from pathlib import Path

project_root  = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))

from pipeline.loaders.derived.load_context_features import load_context_features

def fetch_context_features(): 
    return load_context_features()