from datetime import datetime
from typing import Any

from api_client import get_movies_by_data_api
from database.models import Movie
from database.repository import create_movie_db
from exceptions import PoiskkinoAPIError, SearchMovieNotFoundError
from logging_config import get_logger
from utils import MovieInfo, MovieSearchResult

from .base import BaseService

logger = get_logger(__name__)


class SearchMovieByDataService(BaseService):
    """ """

    is_budget: bool = False

    @classmethod
    async def get_movies(
        cls,
        chat_id: int,
        search_id: str,
        movie_name: str | None = None,
        country: str = "",
        url_subresource: str = "",
    ) -> MovieSearchResult:
        """ """
        logger.info("Film data processing.")
        if movie_name:
            query_data: dict[str, str | int] = {"query": movie_name}
        else:
            query_data = {
                "sortField": "",
                "sortType": -1,
                "year": datetime.now().year,
            }
            if country != "world":
                country_name: str = cls.translation_titles(country)
                query_data |= {"countries.name": country_name}

        try:
            movies_data: list[dict[str, Any]] = get_movies_by_data_api(query_data, url_subresource)
        except PoiskkinoAPIError as exc:
            logger.warning(exc.message)
            raise

        if not movies_data:
            logger.error("No data found for the film.")
            raise SearchMovieNotFoundError()

        movies: list[MovieInfo] = [
            cls.get_movie_info(movie, chat_id, search_id, page)
            for page, movie in enumerate(movies_data, start=1)
        ]
        movie: Movie = await create_movie_db(movies)
        total_pages: int = len(movies_data)

        logger.info("Successfully received data on films.")
        return MovieSearchResult(movie=movie, total_pages=total_pages)
