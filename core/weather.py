import requests
WEATHER_API_KEY="YOUR_OPENWEATHERMAP_API_KEY"
CITY="London"; UNITS="metric"

def get_weather():
    try:
        url=f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={WEATHER_API_KEY}&units={UNITS}"
        d=requests.get(url,timeout=5).json()
        t=d["main"]["temp"]; desc=d["weather"][0]["description"].title()
        return f"{CITY}: {t:.1f}°C, {desc}"
    except: return "Weather unavailable"
