import json

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def countries_kb(
    countries: list[tuple[str, dict[str, str]]] | None = None,
) -> InlineKeyboardMarkup:
    """ """
    if countries is None:
        countries = [
            ("Россия", {"country": "Россия"}),
            ("США", {"country": "США"}),
        ]
    buttons = [
        InlineKeyboardButton(text=country, callback_data=json.dumps(data))
        for country, data in countries
    ]
    button_world = [
        InlineKeyboardButton(
            text="Мир",
            callback_data=json.dumps({"country": "Мир"}),
        ),
    ]
    return InlineKeyboardMarkup(inline_keyboard=[buttons, button_world])
