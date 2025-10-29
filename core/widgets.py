import requests, calendar
from datetime import datetime

NEWS_API_KEY = "YOUR_NEWS_API_KEY"
NEWS_URL = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"

def get_news():
    try:
        res = requests.get(NEWS_URL, timeout=5).json()
        return [a["title"] for a in res.get("articles", [])[:5]]
    except:
        return ["No news available"]

def get_date_time():
    now=datetime.now(); 
    return now.strftime("%A, %d %B %Y"), now.strftime("%H:%M:%S")

def get_calendar():
    n=datetime.now(); 
    return calendar.month(n.year,n.month)
