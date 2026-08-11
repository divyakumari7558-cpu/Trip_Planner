import requests

WEATHER_KEY = "59a70ea57308edb12ac5b4cc8cfc4c43"

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_KEY}&units=metric"
    data = requests.get(url).json()

    try:
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        return temp, desc
    except:
        return None, "Weather not found"