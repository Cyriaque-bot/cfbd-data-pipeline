import sys
from pathlib import Path 
import pandas as pd 
import time
from datetime import datetime 
from bs4 import BeautifulSoup
import requests
from io import StringIO

project_root = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))




# configuration 
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "Applewebkit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# known url (to be update in cas we need)
season_urls = {
    2012: "https://www.sportsmediawatch.com/2012/12/college-football-wrap-tv-ratings-for-almost-every-game-this-season/",
    2013: "https://www.sportsmediawatch.com/college-football-tv-ratings/2013-season/",
    2014: "https://www.sportsmediawatch.com/college-football-tv-ratings/2014-season/",
    2015: "https://www.sportsmediawatch.com/college-football-tv-ratings/2015-season/",
    2016: "https://www.sportsmediawatch.com/college-football-tv-ratings/2016-season/",
    2017: "https://www.sportsmediawatch.com/college-football-tv-ratings/2017-season/",
    2018: "https://www.sportsmediawatch.com/college-football-tv-ratings/2018-season/",
    2019: "https://www.sportsmediawatch.com/college-football-tv-ratings/2019-season/",
    2020: "https://www.sportsmediawatch.com/college-football-tv-ratings/2020-season/"
}

