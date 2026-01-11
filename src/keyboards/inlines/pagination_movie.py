import json

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def build_movie_kb(
    chat_id: int,
    search_id: str,
    page: int,
    total: int,
) -> InlineKeyboardMarkup:
    """ """
    builder: InlineKeyboardBuilder = InlineKeyboardBuilder()
    buttons: list[InlineKeyboardButton] = []

    if page > 1:
        buttons.append(
            InlineKeyboardButton(
                text="⬅️ Назад",
                callback_data=json.dumps(
                    {
                        "c_id": chat_id,
                        "s_id": search_id,
                        "page": page - 1,
                        "total": total,
                    },
                    separators=(",", ":"),
                ),
            ),
        )
    if page < total:
        buttons.append(
            InlineKeyboardButton(
                text="Вперёд ➡️",
                callback_data=json.dumps(
                    {
                        "c_id": chat_id,
                        "s_id": search_id,
                        "page": page + 1,
                        "total": total,
                    },
                    separators=(",", ":"),
                ),
            ),
        )
    builder.row(*buttons)
    builder.row(
        InlineKeyboardButton(
            text=f"{page} из {total} 🎥",
            callback_data="movie_info",
        )
    )
    return builder.as_markup()
