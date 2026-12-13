import sys 
from pathlib import Path

project_root  = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))


from pipeline.scrapers.derived.returning_production import fetch_returning_production

def parse_returning_production(raw_returning_production): 
    list_returning_production = []

    for i_returning_production in raw_returning_production: 
        dict_raw_returning_production = {
            "team_id": int(i_returning_production["team_id"]),
            "season": int(i_returning_production["season"]), 
            "offense_score": float(i_returning_production["offense_score"]), 
            "defense_score": float(i_returning_production["defense_score"]), 
            "special_team": float(i_returning_production["special_team"]),  
            "returning_production_score": float(i_returning_production["returning_production_score"])
        }
        list_returning_production.append(dict_raw_returning_production)

    return list_returning_production


# val = fetch_returning_production()
# print(parse_returning_production(val))