from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from aiogram import F, Router

router = Router()

import app.database.requestsPogodaBot as rq
import app.keyboardsPogodaBot as kb
from app.database.requestsPogodaBot import get_weather1, get_weather2


@router.message(CommandStart())
async def cmd_start(message: Message):
    await rq.set_user(message.from_user.id)
    await message.reply(f"Hi, {message.from_user.first_name}! This bot is not intended for use, but is a test instance. Create by @Pop_it016", reply_markup=kb.main)

@router.message(F.text == "Weather in Bykovo")
async def weather_bykovo(message: Message):
    await message.answer("Loading...")
    weather_data = get_weather1()
    if weather_data:
        await message.answer(f"Weather in Bykovo:\n{weather_data}")
    else:
        await message.answer("error")

@router.message(F.text == "Weather in Volgograd")
async def weather_volgograd(message: Message):
    await message.answer("Loading...")
    weather_data = get_weather2()
    if weather_data:
        await message.answer(f"Weather in Volgograd:\n{weather_data}")
    else:
        await message.answer("error")

@router.message(F.text == "Podpiski")
async def podpiski_list(message: Message):
    await message.answer("Choose podpiski", reply_markup=await kb.categories())

@router.callback_query(F.data.startswith("category_"))
async def podpiski(callback: CallbackQuery):
    await callback.answer("You choose list podpisok")
    await callback.message.answer("Choose product", reply_markup=await kb.items(callback.data.split("_")[1]))

@router.callback_query(F.data.startswith("item_"))
async def podpiski(callback: CallbackQuery):
    item_data = await rq.get_item(callback.data.split("_")[1])
    await callback.answer("You choose product")
    await callback.message.answer(f"Name: {item_data.name}\nDescription: {item_data.description}\nPrice: {item_data.price}₽", 
                                  reply_markup=await kb.knopka_kupit())
    
@router.callback_query(F.data == "buy")
async def buy(callback: CallbackQuery):
    await callback.answer()
    
@router.callback_query(F.data == "back")
async def back(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer("back")