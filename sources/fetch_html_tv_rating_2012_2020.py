import requests
import time
import os 


headers = {
    "User-Agent": "Mozilla/5.0 (windows NT 10.0; win64; x64) "
    "ApplewebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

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

for key_season, val_url in season_urls.items(): 
    resp_tv_rating_2012_2020 = requests.get(val_url, headers = headers, timeout = 15)
    resp_tv_rating_2012_2020.raise_for_status()
    with open(f"data/raw/web/html/tv_rating_{key_season}.html", "w", encoding = "utf-8") as tv_rating_html:
        tv_rating_html.write(resp_tv_rating_2012_2020.text)
    print(f"[{key_season} Page HTML sauvegardée en local]")
    time.sleep(2)

    local_file = f"data/raw/web/html/tv_rating_{key_season}.html"
    if os.path.exists(local_file):
       print(f"[{key_season}] already download, let's continue.")
       continue