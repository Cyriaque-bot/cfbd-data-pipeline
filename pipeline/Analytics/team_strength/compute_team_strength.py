import sys
from pathlib import Path
import pandas as pd 


project_root = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))

# the load 
from pipeline.loaders.external.load_conference_strength_ext import load_conference_strength_ext

# the scrapers 
from pipeline.scrapers.cfbd.teams import fetch_teams
from pipeline.scrapers.cfbd.season_advanced import fetch_season_advanced
from pipeline.scrapers.cfbd.media import fetch_media
from pipeline.scrapers.cfbd.talent import fetch_talent


from pipeline.scrapers.derived.coach_rating import fetch_coach_rating
from pipeline.scrapers.derived.context_features import fetch_context_features
from pipeline.scrapers.derived.returning_production import fetch_returning_production
from pipeline.scrapers.derived.team_top25 import fetch_team_top25
from pipeline.scrapers.derived.conference_strength_cfbd import fetch_conference_strength_cfbd


# the parse
from pipeline.transformation.cfbd.parse_season_advanced import parse_season_advanced
from pipeline.transformation.cfbd.parse_media import parse_media 
from pipeline.transformation.cfbd.parse_talent import parse_talent
from pipeline.transformation.cfbd.parse_teams import parse_teams 

from pipeline.transformation.external.parse_conference_strength_ext import parse_conference_strength_ext

from pipeline.transformation.derived.parse_coach_rating import parse_coach_rating
from pipeline.transformation.derived.parse_returning_production import parse_returning_production
from pipeline.transformation.derived.parse_context_features import parse_context_features
from pipeline.transformation.derived.parse_team_top25 import parse_team_top25
from pipeline.transformation.derived.parse_conference_strength_cfbd import parse_conference_strength_cfbd





def compute_team_strength(
                          val_team, 
                          val_season_advanced, 
                          val_media,
                          val_talent, 
                          val_conference_strength_ext, 
                          val_coaching_rating,
                          val_returning_production, 
                          val_conference_strength, 
                          val_team_top25, 
                          val_context
                          ): 
    # transform all my list in dataframe in order to male m
    df_val_team = pd.DataFrame(val_team)
    df_val_season_advanced = pd.DataFrame(val_season_advanced) 
    df_val_media = pd.DataFrame(val_media)
    df_val_talent = pd.DataFrame(val_talent)
    df_conference_strength_ext = pd.DataFrame(val_conference_strength_ext)
    df_val_coaching_rating = pd.DataFrame(val_coaching_rating)
    df_val_returning_production = pd.DataFrame(val_returning_production)
    df_val_conference_strength_cfbd = pd.DataFrame(val_conference_strength)
    df_val_team_top25 = pd.DataFrame(val_team_top25)
    df_val_context = pd.DataFrame(val_context)

    # reduce columns coming from our different initials dataframe
    df_val_team = df_val_team[["team_id", "school", "mascot", "abbreviation", "conference", "division"]]
    df_val_season_advanced = df_val_season_advanced[[
                                                     "team", "season", "epa_offense", "epa_defense",
                                                     "success_rate_offense", "success_rate_defense", 
                                                     "havoc_offense", "havoc_defense", "finishing_drives_offense",
                                                     "finishing_drives_defense", "field_position_offense", 
                                                     "field_position_defense"
                                                     ]]
    df_val_conference_strength_cfbd = df_val_conference_strength_cfbd[["conference_id", "conference_name", "conference_strength_norm"]]

    # Now in order to make our merge only in team_id and not in team now we will merge some dataframe on df_val_team to retrieve the team_id 
    # team_season_advanced 
    df_val_season_advanced = df_val_season_advanced.merge(
        df_val_team, 
        left_on = "team", 
        right_on =  "school"
    )

    #  df_val_talent
    df_val_talent = df_val_talent.merge(
        df_val_team[["team_id", "school"]], 
        on = "school",
        how = "inner"
    )

    # df_conference_strength_ext
    df_conference_strength_ext = df_conference_strength_ext.merge(
        df_val_team[["team_id", "school"]], 
        left_on = "team",
        right_on = "school"
    )

    # df_val_coaching_rating
    df_val_coaching_rating = df_val_coaching_rating.merge(
        df_val_team[["team_id", "school"]], 
        on = "school",
        how = "inner"
    )
    df_val_team_top25 = df_val_team_top25

    return df_val_returning_production




valteam = fetch_teams()
valseason = fetch_season_advanced()
valscpmedia = fetch_media()
valscptalent = fetch_talent()
valconfexte = load_conference_strength_ext()
valscpcoachrating = fetch_coach_rating()
valretproduct = fetch_returning_production()
val_confe_strength = fetch_conference_strength_cfbd()
valteam_top25 = fetch_team_top25()
valcontext = fetch_context_features()

valparse_team = parse_teams(valteam)
valoparse_season = parse_season_advanced(valseason)
valoparsemedia = parse_media(valscpmedia)
valoparsetalent = parse_talent(valscptalent)
valparseconfval = parse_conference_strength_ext(valconfexte)
valparsecoaching = parse_coach_rating(valscpcoachrating)
valpase_retproduct = parse_returning_production(valretproduct)
valparse_conf_cfbd = parse_conference_strength_cfbd(val_confe_strength)
valparse_top25 = parse_team_top25(valteam_top25)
valparse_context = parse_context_features(valcontext)

print(compute_team_strength(
    valparse_team, 
    valoparse_season, 
    valoparsemedia, 
    valoparsetalent, 
    valparseconfval, 
    valparsecoaching, 
    valpase_retproduct,
    valparse_conf_cfbd, 
    valparse_top25,
    valparse_context
))