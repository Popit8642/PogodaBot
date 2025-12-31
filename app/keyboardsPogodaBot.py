from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from app.database.requestsPogodaBot import get_categories, get_podpiski

main = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Weather in Bykovo"),
                                      KeyboardButton(text="Weather in Volgograd")],
                                     [KeyboardButton(text="Podpiski")]],
                            resize_keyboard=True,
                            input_field_placeholder="Select an item")


async def categories():
    all_categories = await get_categories()
    keyboard = InlineKeyboardBuilder()
    for category in all_categories:
        keyboard.add(InlineKeyboardButton(text=category.name, callback_data=f"category_{category.id}"))
    keyboard.add(InlineKeyboardButton(text="Back", callback_data="back"))
    return keyboard.adjust(2).as_markup()

async def items(category_id):
    all_items = await get_podpiski(category_id)
    keyboard = InlineKeyboardBuilder()
    for item in all_items:
        keyboard.add(InlineKeyboardButton(text=item.name, callback_data=f"item_{item.id}"))
    keyboard.add(InlineKeyboardButton(text="Back", callback_data="back"))
    return keyboard.adjust(2).as_markup()

async def knopka_kupit():
    keyboard = InlineKeyboardBuilder()
    keyboard.add(InlineKeyboardButton(text="Buy", callback_data="buy"))
    keyboard.add(InlineKeyboardButton(text="Back", callback_data="back"))
    return keyboard.adjust(2).as_markup()