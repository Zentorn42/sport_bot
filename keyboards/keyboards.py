from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup

def sing_up():
    return InlineKeyboardMarkup(
            inline_keyboard=[
            [
                InlineKeyboardButton(
                    text= "Записатися",
                    callback_data="sign_up"
                )
            ]
            ]

        )