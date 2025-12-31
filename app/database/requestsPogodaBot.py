from sqlalchemy import select
import requests

from PogodaBot import CITY1, CITY2, API_KEY
from app.database.modelsPogodaBot import async_session
from app.database.modelsPogodaBot import User, Item, Category


async def set_user(tg_id):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.tg_id == tg_id))

        if not user:
            session.add(User(tg_id=tg_id))
            await session.commit()

async def get_categories():
    async with async_session() as session:
        return await session.scalars(select(Category))
    
async def get_podpiski(category_id):
    async with async_session() as session:
        return await session.scalars(select(Item).where(Item.category == category_id))
    
async def get_item(item_id):
    async with async_session() as session:
        return await session.scalar(select(Item).where(Item.id == item_id))
    
def get_weather1():
    url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={CITY1}&lang=ru"
    try:
        response = requests.get(url)
        data = response.json()
        if 'error' in data:
            return None
        weather = (
f"""
🌡 Temperature: {data['current']['temp_c']}°C
🥶 Feels like: {data['current']['feelslike_c']}°C
💨 Wind: {data['current']['wind_kph']} км/ч
💧 Humidity: {data['current']['humidity']}%
☁ State: {data['current']['condition']['text']}
"""
        )
        return weather
    except Exception:
        return None
    
def get_weather2():
    url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={CITY2}&lang=ru"
    try:
        response = requests.get(url)
        data = response.json()
        if 'error' in data:
            return None
        weather = (
f"""
🌡 Temperature: {data['current']['temp_c']}°C
🥶 Feels like: {data['current']['feelslike_c']}°C
💨 Wind: {data['current']['wind_kph']} км/ч
💧 Humidity: {data['current']['humidity']}%
☁ State: {data['current']['condition']['text']}
"""
        )
        return weather
    except Exception:
        return None