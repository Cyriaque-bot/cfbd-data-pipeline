import pandas as pd 
from pathlib import Path
import sys 

project_root = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))



from pipeline.analytics.context.style_of_play import compute_style_of_play
from pipeline.analytics.context.weather_impact import compute_weather_features
from pipeline.analytics.context.weather_features import compute_weather_schock, compute_weather_familiarity, compute_weather_resilience
from pipeline.analytics.context.weather_features import compute_weather_advantage, compute_weather_performance_index
from pipeline.analytics.context.recent_offense_defense import compute_recent_offense_defense
from pipeline.analytics.context.injuries_proxies import compute_injuries_proxies
from pipeline.analytics.context.pressure_proxies import compute_pressure_proxies
from pipeline.analytics.context.momentum import compute_streaks, compute_recent_margin, normalize_column_features, compute_momentum_score
from pipeline.analytics.context.momentum import compute_momentum_differential, adjust_momentum_with_wpi
from pipeline.analytics.context.schedule_difficulty import compute_schedule_difficulty, compute_schedule_difficulty_rolling,compute_schedule_difficulty_weighted 


def build_context_features(
        df_team_stats, 
        df_weather, 
        df_rivalries, 
        df_media, 
        df_rankings,
        df_conf_strength
): 
    # before transform our games in dataframe

    df = df_team_stats.sort_values(["team_id", "season", "week"]).reset_index(drop = True)

    # style de jeu (run/pass/balanced + 3rd/4th  down)
    df_style = compute_style_of_play(df_team_stats)
    df = df.merge(
                  df_style[["team_id", "style_score"]],
                  on = "team_id", 
                  how = "left"
                  )
    # Meteo (weather_score_norm + impacts + WPI)
    df_weather_features =  compute_weather_features(df_weather, df_style, df_team_stats)
    df = df.merge(
        df_weather_features[
            ["game_id", "team_id", "wind_impact", "rain_impact", "temperature_impact", "humidity_impact",
              "weather_score_raw", "weather_score_norm", "weather_sensitivity", "game_indoors"]
        ], 
        on = ["game_id", "team_id"], 
        how = "left"
    )

    # weather shock / familiarity / resilience / advantage / WPI

    df = compute_weather_schock(df)
    df = compute_weather_familiarity(df)
    df = compute_weather_resilience(df)
    df = compute_weather_advantage(df)
    df = compute_weather_performance_index(df)

    # print("=== APRES merge_weather ===")
    # print(df.columns)

    # recent offense & defense 
    df = compute_recent_offense_defense(df)

    # injuries proxies
    df = compute_injuries_proxies(df)

    # pressure proxies
    df = compute_pressure_proxies(df, df_rivalries , df_media, df_rankings)

    # momentum
    df = compute_streaks(df)
    df = compute_recent_margin(df)
    df = normalize_column_features(df)
    df = compute_momentum_score(df)
    df = compute_momentum_differential(df)
    df = adjust_momentum_with_wpi(df)

    # integration of my  add_opponent_conference_strenght

    df = df.merge(
        df_conf_strength[
            [
                "game_id", "team_id", "opponent_id", "team_conference_avg_win_rate", "team_conference_avg_opponent_margin_norm", "team_conference_strength_norm", 
                "opponent_conference_avg_win_rate", "opponent_conference_avg_opponent_margin_norm", "opponent_conference_strength_norm"
            ]
        ], 
        on = ["game_id", "team_id", "opponent_id"], 
        how = "left"
    )
    
    # schedule difficulty
    df = compute_schedule_difficulty(df)
    df = compute_schedule_difficulty_rolling(df)
    df = compute_schedule_difficulty_weighted(df)

    # transform df in json 
    df = df.to_json(orient = "records", indent = 4)

    # write contexte
    with open("data/raw/derived/context_features_sample.json", "w") as json_context_features: 
         json_context_features.write(df)

    return "🤸 the file has been copied succesfully" 




# from pipeline.scrapers.derived.merge_team import fetch_merge_team
# from pipeline.scrapers.cfbd.weathers import fetch_weather
# from pipeline.scrapers.cfbd.rivalries import fetch_rivalries
# from pipeline.scrapers.cfbd.media import fetch_media
# from pipeline.scrapers.cfbd.rankings import fetch_rankings
# from pipeline.scrapers.derived.add_opponent_conference_strength import fetch_add_opponent_conference_strength



# # parsing 

# from pipeline.transformation.derived.parse_merge_team import parse_merge_team
# from pipeline.transformation.cfbd.parse_weathers import parse_weathers
# from pipeline.transformation.cfbd.parse_rivalries import parse_rivalries
# from pipeline.transformation.cfbd.parse_rankings import parse_rankings
# from pipeline.transformation.cfbd.parse_media import parse_media
# from pipeline.transformation.derived.parse_add_opponent_conference_strength import parse_add_opponent_conference_strength



# vall_merge = fetch_merge_team()
# df_merge_stats = pd.DataFrame(parse_merge_team(vall_merge))

# vallweather = fetch_weather()
# df_weather =  pd.DataFrame(parse_weathers(vallweather))


# vallrivalries = fetch_rivalries()
# df_rivalries =  pd.DataFrame(parse_rivalries(vallrivalries))

# vallprime_games = fetch_media()
# df_prime_games =  pd.DataFrame(parse_media(vallprime_games))

# vall_rankings = fetch_rankings()
# df_rankings =  pd.DataFrame(parse_rankings(vall_rankings))

# vallconf = fetch_add_opponent_conference_strength()
# df_conf_strength = pd.DataFrame(parse_add_opponent_conference_strength(vallconf))



# df_context = build_context_features(
#         df_merge_stats,
#         df_weather, 
#         df_rivalries, 
#         df_prime_games,
#         df_rankings, 
#         df_conf_strength

# )
# print(df_context)