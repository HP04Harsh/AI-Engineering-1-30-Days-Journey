# This is my tool file
import random,requests
import string

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

def get_weather(city: str = "Nagpur"):
    weather = requests.get(f"https://wttr.in/{city}?format=%C+%t")
    if weather.status_code == 200:
        return weather.text
    else:
        return "Unable to fetch weather data."


print(generate_password())
print(get_weather("Nagpur"))