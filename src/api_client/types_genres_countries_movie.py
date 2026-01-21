import requests

from config import settings
from logging_config import get_logger

logger = get_logger(__name__)


def get_types_genres_countries_movie_api(value: str) -> list[dict[str, str]]:
    """Get all types or genres or countries of movies from the database."""
    logger.debug("All %s of movies from the database", value)

    params: dict[str, str] = {"field": value}
    response = requests.get(
        url=settings.poiskkino_api.url_custom_search,
        headers=settings.poiskkino_headers,
        params=params,
    )

    logger.info("Movie %s from the database were retrieved successfully.", value)
    return response.json()
