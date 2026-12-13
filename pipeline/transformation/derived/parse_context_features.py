import sys 
from pathlib import Path

project_root  = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))


from pipeline.scrapers.derived.context_features import fetch_context_features

def parse_context_features(raw_context_features): 
    list_context_features = []

    for i_context_features in raw_context_features: 
        dict_context_features = {

            "team_id" : int(i_context_features["team_id"]), 
            "season" : int(i_context_features["season"]), 
            "injury_proxy_norm" : float(i_context_features["injury_proxy_norm"]), 
            "weather_score_norm" : float(i_context_features["weather_score_norm"]), 
            "weather_resilience" : float(i_context_features["weather_resilience"]), 
            "momentum_score" : float(i_context_features["momentum_score"]), 
            "momentum_differential" : float(i_context_features["momentum_differential"]), 
            "pressure_index" : float(i_context_features["pressure_index"]), 
            "schedule_difficulty_norm" : float(i_context_features["schedule_difficulty_norm"]), 
            "schedule_difficulty_weighted_3_norm" : float(i_context_features["schedule_difficulty_weighted_3_norm"])

        }
        list_context_features.append(dict_context_features)


    return list_context_features

# val = fetch_context_features()
# print(parse_context_features(val))