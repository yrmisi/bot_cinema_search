import json

from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    CallbackQuery,
    FSInputFile,
    InaccessibleMessage,
    InlineKeyboardMarkup,
    MaybeInaccessibleMessageUnion,
    Message,
    URLInputFile,
    User,
)

from exceptions import PoiskkinoAPIError, SearchMovieNotFoundError
from keyboards.inlines import build_kb, build_movie_kb
from logging_config import get_logger
from services import MessageMovieService, SearchMovieByDataService
from utils import MovieSearchResult, build_poster_input, create_search_id

logger = get_logger(__name__)
router = Router()


@router.message(Command("new"))
async def new_movie(message: Message) -> None:
    """ """
    user: User | None = message.from_user
    if user is None:
        logger.error("User not found")
        return

    logger.info(
        "The user (full name - %s, id - %s) sent a new movie",
        user.full_name,
        user.id,
    )
    data: list[dict[str, str]] = [
        {"country": "Россия", "slug": "russia"},
        {"country": "США", "slug": "usa"},
    ]
    data_latest_row: dict[str, str] = {"country": "Мир", "slug": "world"}
    key: str = "country"

    kb: InlineKeyboardMarkup = build_kb(data, data_latest_row, key)
    await message.answer("Выбери страну для новинок кино.", reply_markup=kb)


@router.callback_query(lambda call: "country" in call.data)
async def select_country_callback(callback: CallbackQuery, state: FSMContext) -> None:
    """ """
    data: str | None = callback.data

    if not data:
        await callback.answer("Список стран пуст")
        return

    data_dict: dict[str, str | int] = json.loads(data)

    await state.update_data(country=data_dict["country"])
    msg: MaybeInaccessibleMessageUnion | None = callback.message

    # защита от None и InaccessibleMessage
    if msg is None or isinstance(msg, InaccessibleMessage):
        await callback.answer("Сообщение недоступно")
        return

    await get_new_movie_country(msg, state)


async def get_new_movie_country(message: Message, state: FSMContext) -> Message | None:
    """ """
    user: User | None = message.from_user
    if user is None:
        logger.error("User not found")
        return

    logger.info(
        "The user (full name - %s, id - %s) has selected a country.",
        user.full_name,
        user.id,
    )
    country: str | None = await state.get_value("country")
    await state.clear()

    if country is None:
        return await message.answer("Страна не выбрана")

    search_id: str = create_search_id()
    try:
        movie_result: MovieSearchResult = await SearchMovieByDataService.get_movies(
            chat_id=message.chat.id,
            search_id=search_id,
            country=country,
        )
    except SearchMovieNotFoundError as exc:
        logger.error(exc.message)
        return await message.answer("По этому запросу ничего не нашёл 😔")
    except PoiskkinoAPIError as exc:
        logger.warning(exc.message)
        return await message.answer(
            "🎬 К сожалению, сейчас не удалось найти фильм. Попробуйте снова через пару минут!"
        )

    input_photo: URLInputFile | FSInputFile = build_poster_input(movie_result.movie.poster_url)
    message_movie: str = MessageMovieService.get_message_info_movie(movie_result.movie)
    kb: InlineKeyboardMarkup = build_movie_kb(
        message.chat.id,
        search_id,
        1,
        movie_result.total_pages,
    )

    await message.answer_photo(photo=input_photo, caption=message_movie, reply_markup=kb)
