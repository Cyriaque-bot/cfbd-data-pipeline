import pandas as pd 
from pathlib import Path 
import sys 
import json
import requests
from io import StringIO
from bs4 import BeautifulSoup 
from datetime import datetime
import time
import re 
from typing import Any



project_root = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))




# fonction to extract all weeks
def extract_week(texte_tv_rating_2012_to_2020: str) -> str | None: 
    if not texte_tv_rating_2012_to_2020: 
        return None 
    match_week = re.search(
        r"\b(?:BOWL\s+WEEK|WEEK)\s+[A-Z0-9]+\b", 
        texte_tv_rating_2012_to_2020, 
        flags = re.IGNORECASE
    )
    if match_week: 
        # normalizing space and case
        return re.sub(r"\s+", " ", match_week.group(0).strip().title())
        
 # fonction to extract all date time        
def extract_date_time(texte_tv_rating_2012_to_2020): 
    if not texte_tv_rating_2012_to_2020: 
        return None 
    match_date_time  = re.search(
        # première étape les dates au format monday, december 1
        (
        r"\b(?:((?:monday,|tuesday,|wednesday,|thursday,|friday,|saturday,|sunday,)\s+(?:january|february|august|september|october|november|december)\s+\d{1,2}\s+\d{1,2}[:]\d{2}\s*(?:PM|AM)\b))|" 
        # deuxième étape des dates ceux au format "Thu., 10/11/12"
        r"((?:mon\.,?|tue\.,?|wed\.,?|thu\.,?|fri\.,?|sat\.,?|sun\.,?)\s+(\d{1,2}/\d{1,2}/\d{1,2})\s((?:\d{1,2}\s*(?:AM|PM))|(?:\d{1,2}:\d{2}\s*(?:AM|PM))))|"
        # troisième étape des dates ceux de la forme "Jan. 8, 8:00 PM", "Dec. 3, Noon"
        r"((?:jan\.|feb\.|aug\.|sep\.|oct\.|nov\.|dec\.)\s+\d{1,2},?\s+(?:(?:\d{1,2}:\d{2}\s*(?:PM|AM))|(?:\d{1,2}\s*(?:PM|AM))|Noon))|"
        # dernière étape des dates ceux de la forme "1/7, 8:00p, 11/27, Noon"
        r"((?:\d{1,2}/\d{1,2},?)\s*(?:(?:(\d{1,2}:\d{1,2}\s*(?:am?|pm?))|Noon)))"
        ), 
        texte_tv_rating_2012_to_2020, 
        flags = re.IGNORECASE
    )
    if match_date_time: 
        val_match_date_time =  re.sub(r"\s+", " ",match_date_time.group(0).strip())
        return val_match_date_time


# concat extract_year and val_extract_date_time
def extract_year_date_time(val_extract_date_time, val_extract_year): 
    # security 
    if not val_extract_date_time or not val_extract_year: 
        return val_extract_date_time
    if re.search( 
        r"\b(?:monday,|tuesday,|wednesday,|thursday,|friday,|saturday,|sunday,)\s+(?:january|february|august|september|october|november|december)\s+\d{1,2}\s+\d{1,2}[:]\d{2}\s*(?:PM|AM)\b",
            val_extract_date_time, 
            flags = re.IGNORECASE
        ):
        return re.sub(r"(\d{1,2})(\s+\d{1,2}:\d{2})", rf"\1, {val_extract_year}\2", val_extract_date_time)

    elif re.search( 
        r"((?:mon\.,?|tue\.,?|wed\.,?|thu\.,?|fri\.,?|sat\.,?|sun\.,?)\s+(\d{1,2}/\d{1,2}/\d{1,2})\s((?:\d{1,2}\s*(?:AM|PM))|(?:\d{1,2}:\d{2}\s*(?:AM|PM))))", 
        val_extract_date_time, 
        flags = re.IGNORECASE
        ): 
        return re.sub(r"(\d{1,2}/\d{1,2}/)\d{1,2}", rf"\g<1>{val_extract_year}", val_extract_date_time)
    
    elif re.search(
        r"((?:jan\.|feb\.|aug\.|sep\.|oct\.|nov\.|dec\.)\s+\d{1,2},?\s+(?:(?:\d{1,2}:\d{2}\s*(?:PM|AM))|(?:\d{1,2}\s*(?:PM|AM))|Noon))", 
        val_extract_date_time, 
        flags = re.IGNORECASE
        ): 
        return re.sub(r"(\d{1,2},?)", rf"\1 {val_extract_year}", val_extract_date_time, count = 1)
    else: 
        return re.sub(r"(\d{1,2}/\d{1,2})", rf"\1/{val_extract_year}", val_extract_date_time, count = 1)
        
# scraping function 
def tv_rating_2012_to_2020(season): 

    with open(f"data/raw/web/html/tv_rating_{season}.html", "r", encoding = "utf-8") as tv_rating_2012_2020:
         soup_tv_rating_2012_to_2020 = BeautifulSoup(tv_rating_2012_2020.read(), "html.parser")

    table_tv_rating_2012_to_2020 = soup_tv_rating_2012_to_2020.find_all("table")

    data_2012_to_2020 = []
    val_extract_year_2012_2020 = str(season)
    current_date_2012_2020 = None
    current_week_2012_2020 = None

    for table_2012_2020 in table_tv_rating_2012_to_2020: 
        #retrieve the week in the title juste before the table
        previous_title_2012_2020 = table_2012_2020.find_previous(["h2", "h3", "h4"])
        if previous_title_2012_2020: 
            week_found_2012_2020 = extract_week(previous_title_2012_2020.getText(" ", strip = True))
            if week_found_2012_2020: 
                current_week_2012_2020 = week_found_2012_2020

        for tr_2012_2020 in table_2012_2020.find_all("tr"): 
        
                cel_tv_rating_2012_to_2020 = [td_2012_2020.get_text(strip = True) for td_2012_2020 in tr_2012_2020.find_all(["td", "th"])]
                if not cel_tv_rating_2012_to_2020: 
                    continue
                line_2012_to_2020 = " ".join(cel_tv_rating_2012_to_2020)

                # first case line is a week title (2012 cases)
                week_line_2012_2020 = extract_week(line_2012_to_2020)
                if week_line_2012_2020 and len(cel_tv_rating_2012_to_2020) <= 2: 
                    current_week_2012_2020 = week_line_2012_2020
                    continue
                # second case line is a subtitle case (2013 to 2016 cases)
                if len(cel_tv_rating_2012_to_2020) <= 2:
                    val_extract_date_time = extract_date_time(line_2012_to_2020)
                    if val_extract_date_time: 
                        current_date_2012_2020 = extract_year_date_time(val_extract_date_time, val_extract_year_2012_2020)
                    continue
                # ignoring colums headers("Rtg", "date", "#")
                if cel_tv_rating_2012_to_2020[0].lower().startswith(("rtg", "rating", "date", "#")):
                    continue

                # 2012 specifique case
                if season == 2012: 
                    d_first_cel = extract_date_time(cel_tv_rating_2012_to_2020[0])
                    if d_first_cel: 
                       current_date_2012_2020 = extract_year_date_time(d_first_cel, val_extract_year_2012_2020)
                       cel_tv_rating_2012_to_2020 = cel_tv_rating_2012_to_2020[1:]# we remove the date in order to keep only [Rating, Away, Home , Time , Net]
                    if len(cel_tv_rating_2012_to_2020) == 5: 
                        row = {
                            "rtg": cel_tv_rating_2012_to_2020[0], "vwrs": None, "away": cel_tv_rating_2012_to_2020[1], "home":cel_tv_rating_2012_to_2020[2], 
                            "game": f"{cel_tv_rating_2012_to_2020[1]} vs {cel_tv_rating_2012_to_2020[2]}", "conf":None, 
                            "time": cel_tv_rating_2012_to_2020[3], "net": cel_tv_rating_2012_to_2020[4], 
                            "date": current_date_2012_2020, "week": current_week_2012_2020, "season": season
                        }
                        data_2012_to_2020.append(row)
                    continue
                # common cases 2013-2020()
                d_match = extract_date_time(line_2012_to_2020)
                if d_match: 
                    current_date_2012_2020 = extract_year_date_time(d_match, val_extract_year_2012_2020)
    

                row: dict[str, Any] = {f"col_tv_rating_2012_to_2020_{i}": val for i , val in enumerate(cel_tv_rating_2012_to_2020)}

                row["date"] = current_date_2012_2020
                row["week"] = current_week_2012_2020
                row["season"] = season
                data_2012_to_2020.append(row)

    return data_2012_to_2020

if __name__ == "__main__": 

    all_data_tv_rating_2012_2020 = []
    for s_2012_2020 in range(2012, 2021):
        line_2012_2020 = tv_rating_2012_to_2020(s_2012_2020)
        all_data_tv_rating_2012_2020.extend(line_2012_2020)
        print(f"[{s_2012_2020}] {len(line_2012_2020)} extract lines")

    df_final = pd.DataFrame(all_data_tv_rating_2012_2020)
    # convert to csv

    df_final.to_csv("data/raw/external/data_tv_rating_2012_to_2020_ext.csv", index = False, encoding = "utf-8-sig") 
    print("🤸global csv file successfully generated !")

               




