import json

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def build_kb(
    call_data: list[dict[str, str]],
    data_latest_row: dict[str, str],
    key: str,
    row_size: int = 2,
) -> InlineKeyboardMarkup:
    """ """
    builder: InlineKeyboardBuilder = InlineKeyboardBuilder()

    for data in call_data:
        builder.button(
            text=data[key], callback_data=json.dumps({key: data["slug"]}, separators=(",", ":"))
        )

    builder.adjust(row_size)
    builder.row(
        InlineKeyboardButton(
            text=data_latest_row[key],
            callback_data=json.dumps({key: data_latest_row["slug"]}, separators=(",", ":")),
        )
    )
    return builder.as_markup()
