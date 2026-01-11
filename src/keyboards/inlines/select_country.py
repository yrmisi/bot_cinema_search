import json

from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def build_countries_kb(
    countries: list[dict[str, str]] | None = None,
    row_size: int = 2,
) -> InlineKeyboardMarkup:
    """ """
    if countries is None:
        countries = [
            {"country": "Россия"},
            {"country": "США"},
            {"country": "Мир"},
        ]
    builder: InlineKeyboardBuilder = InlineKeyboardBuilder()

    for data in countries:
        builder.button(text=data["country"], callback_data=json.dumps(data))

    builder.adjust(row_size)

    return builder.as_markup()
