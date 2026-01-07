import json
from datetime import date

from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InaccessibleMessage, Message, User

from keyboards.inlines import countries_kb
from logging_config import get_logger
from utils import NewMovieState

logger = get_logger(__name__)
router = Router()


@router.message(Command("new"))
async def new_movie(message: Message, state: FSMContext):
    user: User | None = message.from_user
    if user is None:
        logger.error("User not found")
        return

    logger.info(
        "The user (full name - %s, id - %s) sent a new movie",
        user.full_name,
        user.id,
    )
    await state.set_state(NewMovieState.movie)

    kb = countries_kb()
    await message.answer("Выбери страну для новинок кино.", reply_markup=kb)
    current_year: int = date.today().year


@router.callback_query(lambda call: "country" in call.data)
async def select_country_callback(callback: CallbackQuery, state: FSMContext):

    data = callback.data

    if not data:
        await callback.answer("Список стран пуст")
        return

    data_dict: dict[str, str | int] = json.loads(data)

    await state.update_data(country=data_dict["country"])
    msg = callback.message

    # защита от None и InaccessibleMessage
    if msg is None or isinstance(msg, InaccessibleMessage):
        await callback.answer("Сообщение недоступно")
        return

    await get_new_movie_country(msg, state)


async def get_new_movie_country(message: Message, state: FSMContext):
    print(1111)
    country = await state.get_value("country")
    await state.clear()

    if country is None:
        return
    await message.answer(text=country)
