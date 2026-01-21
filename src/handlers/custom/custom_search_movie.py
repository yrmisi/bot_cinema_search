from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, User
from aiogram.utils.markdown import hbold

from keyboards.inlines import build_kb
from logging_config import get_logger
from services import CustomSearchMovieService

logger = get_logger(__name__)
router = Router()


@router.message(Command("custom"))
async def custom_search_handler(message: Message, state: FSMContext):
    """ """
    user: User | None = message.from_user
    if user is None:
        logger.error("User not found")
        return

    logger.info(
        "The user (full name - %s, id - %s) custom movie search.",
        user.full_name,
        user.id,
    )
    get_types_movie: list[dict[str, str]] = (
        CustomSearchMovieService.get_type_or_genre_or_country_movie(value="type")
    )
    data_latest_row: dict[str, str] = {"cs": "Стоп", "slug": 'Stop'}
    key: str = "cs"

    kb = build_kb(get_types_movie, data_latest_row, key)

    text: str = f"{hbold("Универсальный поиск по параметрам!")}\n\nВыбери тип кинопроизведения."
    await message.answer(text, reply_markup=kb)
