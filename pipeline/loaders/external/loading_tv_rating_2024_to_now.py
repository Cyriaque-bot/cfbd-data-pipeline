import sys
from pathlib import Path
import pandas as pd
import time 
from datetime import datetime
from playwright.sync_api import sync_playwright

project_root = Path(__file__).resolve().parents[3]
sys.path.append(str(project_root))




urls = { 
        2025 : "https://tvmediablog.substack.com/p/2025-college-football-viewership", 
        2026 : "https://tvmediablog.substack.com/p/2026-college-football-viewership"
    }
    
def load_tv_rating_2025_to_2026(url , season): 
    print(f"\n -> Scraping saison {season}")


# print(load_tv_rating_2025_to_2026())