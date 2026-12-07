import requests
from datetime import datetime

def describe_weather(weather_code):

    if weather_code == 0:
        return "Ясно"
    elif weather_code == 1:
        return "Преимущественно ясно"
    elif weather_code == 2:
        return "Переменная облачность"
    elif weather_code == 3:
        return "Пасмурно"
    elif weather_code in [45, 48]:
        return "Туман"
    elif weather_code in [51, 53, 55, 61, 63, 65]:
        return "Дождь"
    elif weather_code in [71, 73, 75, 77]:
        return "Снег"
    elif weather_code >= 95:
        return "Гроза"
    else:
        return "Другие погодные условия"

def get_weather_icon(weather_code):
    if weather_code == 0:
        return "☀️"
    elif weather_code in [1, 2]:
        return "🌤️"
    elif weather_code == 3:
        return "☁️"
    elif weather_code in [45, 48]:
        return "🌫️"
    elif weather_code in [51, 53, 55, 61, 63, 65]:
        return "🌧️"
    elif weather_code in [71, 73, 75, 77]:
        return "🌨️"
    elif weather_code >= 95:
        return "🌩️"
    else:
        return "🌡️"

def convert_wind_speed(speed):
    return round(speed / 3.6, 1)

def get_city_coordinates(city):
    print("Получено название города: ", repr(city))
    
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "ru",
        "format": "json"
    }

    geo_response = requests.get(
        geo_url, 
        params=geo_params, 
        timeout=10
    )
        
    geo_response.raise_for_status()
    
    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return None
    
    latitude = geo_data["results"][0]["latitude"]
    longitude = geo_data["results"][0]["longitude"]
    city_name = geo_data["results"][0]["name"]

    return latitude, longitude, city_name

def get_weather(latitude, longitude):  
    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m,relative_humidity_2m,weather_code",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code",
        "forecast_days": 7,
        "timezone": "auto"
    }
    
    response = requests.get(
        url, 
        params=params,
        timeout=10
    )
    
    response.raise_for_status()
    
    data = response.json()
    
    return data

def show_weather(city_name, weather):
    weather_code = weather["weather_code"]
    
    description = describe_weather(weather_code)
    
    wind_speed = convert_wind_speed(
        weather["wind_speed_10m"]
    )
    
    print()
    print("========== ПОГОДА ==========")
    print("Город: ", city_name)
    print("Время получения данных: ", datetime.now().strftime("%d.%m.%Y %H:%M:%S"))
    print("Температура: ", weather["temperature_2m"], "'C")
    print("Погодные условия: ", description)
    print("Ветер: ", round(wind_speed, 1), "м/с")
    print("Влажность: ", weather["relative_humidity_2m"], "%")
    print("=============================")

def show_forecast(weather):
    daily = weather["daily"]

    print()
    print("======== ПРОГНОЗ НА 7 ДНЕЙ ========")

    for i in range(len(daily["time"])):
        
        date = daily["time"][i]

        date_object = datetime.strptime(date, "%Y-%m-%d")

        day_name = date_object.strftime("%A")

        date_formatted = date_object.strftime("%d.%m.%Y")

        days = {
            "Monday": "Понедельник",
            "Tuesday": "Вторник",
            "Wednesday": "Среда",
            "Thursday": "Четверг",
            "Friday": "Пятница",
            "Saturday": "Суббота",
            "Sunday": "Воскресенье"
        }

        day_name = days[day_name]

        temp_max = daily["temperature_2m_max"][i]
        temp_min = daily["temperature_2m_min"][i]

        rain = daily["precipitation_probability_max"][i]

        weather_code = daily["weather_code"][i]

        description = describe_weather(weather_code)

        icon = get_weather_icon(weather_code)

        print()
        print("Дата: ", day_name + ",", date_formatted)
        print("Температура: ", temp_min, "'С -", temp_max, "'С")
        print("Погода: ", icon, description)
        print("Вероятность осадков: ", rain, "%")

    print("===================================")

def main():
    while True:
        city = input("\nВведите название города (или 'выход' для завершения): ").strip()

        if city.lower() == "выход":
            print("Программа завершена")
            break

        if not city:
            print("Ошибка: название города не введено")
            continue

        try:
            city_data = get_city_coordinates(city)

            if city_data is None:
                print("Город не найден")
                continue

            latitude, longitude, city_name = city_data

            print("Найден город: ", city_name)

            weather_data = get_weather(latitude, longitude)

            show_weather(city_name, weather_data["current"])

            show_forecast(weather_data)

        except requests.exceptions.RequestException as error:
            print("Ошибка запроса: ", error)

if __name__ == "__main__":
    main()