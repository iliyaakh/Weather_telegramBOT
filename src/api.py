import json as j 
import requests 

def get_city(city):
    url = f"http://api.weatherapi.com/v1/forecast.json?key=de5f1da10b0e470ea2a90124250408&q={city}&days=5"
    try:
        respoonse = requests.get(url)
        if respoonse.status_code != 200 :
            return'page not finde'
        else:
            respoonse = respoonse.json()
            rate = respoonse['location']['name']
            return rate
    except requests.RequestException:
        return None 
    

def get_date(city):
    url = f"http://api.weatherapi.com/v1/forecast.json?key=de5f1da10b0e470ea2a90124250408&q={city}&days=5"
    respoonse = requests.get(url)
    if respoonse.status_code != 200 :
        return'page not finde'
    else:
        respoonse = respoonse.json()
        rate = respoonse['location']['localtime']
        return rate

def get_temp_c(city):
    url = f"http://api.weatherapi.com/v1/forecast.json?key=de5f1da10b0e470ea2a90124250408&q={city}&days=5"
    respoonse = requests.get(url)
    if respoonse.status_code != 200 :
        return'page not finde'
    else:
        respoonse = respoonse.json()
        rate = respoonse['current']['temp_c']
        return rate
    
def get_temp_f(city):
    url = f"http://api.weatherapi.com/v1/forecast.json?key=de5f1da10b0e470ea2a90124250408&q={city}&days=5"
    respoonse = requests.get(url)
    if respoonse.status_code != 200 :
        return'page not finde'
    else:
        respoonse = respoonse.json()
        rate = respoonse['current']['temp_f']
        return rate
    
def get_condition(city):
    url = f"http://api.weatherapi.com/v1/forecast.json?key=de5f1da10b0e470ea2a90124250408&q={city}&days=5"
    respoonse = requests.get(url)
    if respoonse.status_code != 200 :
        return'page not finde'
    else:
        respoonse = respoonse.json()
        rate = respoonse['current']['condition']['text']
        return rate
    
def get_humidity(city):
    url = f"http://api.weatherapi.com/v1/forecast.json?key=de5f1da10b0e470ea2a90124250408&q={city}&days=5"
    respoonse = requests.get(url)
    if respoonse.status_code != 200 :
        return'page not finde'
    else:
        respoonse = respoonse.json()
        rate = respoonse['current']['humidity']
        return rate