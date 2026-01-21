from api_client.types_genres_countries_movie import get_types_genres_countries_movie_api

from .base import BaseService


class CustomSearchMovieService(BaseService):
    """ """

    @classmethod
    def get_type_or_genre_or_country_movie(cls, value: str) -> list[dict[str, str]]:
        """ """
        types_countries_genres_movie = get_types_genres_countries_movie_api(value)

        if value == "type":
            return [
                {"cs": cls.translation_titles(param["name"]), "slug": param["slug"]}
                for param in types_countries_genres_movie
            ]
        return [
            {"cs": param["name"], "slug": param["slug"]} for param in types_countries_genres_movie
        ]
