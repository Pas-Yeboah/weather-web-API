from pyowm.owm import OWM
from dotenv import load_dotenv
import os
 
load_dotenv()
API_KEY = os.getenv('API_KEY')



owm = OWM(API_KEY)
weather_manager = owm.weather_manager()
flag =True
while flag==True:
    location = input('Please enter your location here: ')
    try:
        observation = weather_manager.weather_at_place(location)
        w = observation.weather

        weather_wind = w.wind
        weather_status = w.detailed_status
        weather_humidty = w.humidity
        weather_temperature = w.temperature('celsius')["temp"] 

        print(f'''
            The temperature is currently at {weather_temperature}°C, indicating a comfortable climate. The humidity level stands at {weather_humidty}%, 
            which may contribute to a feeling of warmth or mugginess in the air. Additionally, the wind speed is recorded at {weather_wind} km/h, 
            providing a gentle breeze that enhances the overall experience of the day. The current weather status is {weather_status}, which reflects 
            the overall atmospheric conditions, such as sunny, cloudy, rainy, or stormy.
            Overall, the weather in {location} is characterized by these key metrics, which together create a pleasant environment for outdoor activities or relaxation.
            ''')
        flag = False
    except :
        print("Sorry enter an actual location")
        continue