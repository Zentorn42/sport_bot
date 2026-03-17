from aiogram import Router
from aiogram import types
from aiogram.filters import Command
from keyboards.keyboards import sing_up

router = Router()

@router.message(Command("start"))
async def start_handler(message: types.Message) -> None:
    await message.answer("Привет",reply_markup=sing_up())