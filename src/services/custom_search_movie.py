from api_client.types_genres_countries_movie import get_types_genres_countries_movie_api


class CustomSearchMovieService:
    """ """

    @staticmethod
    def get_type_or_genre_or_country_movie(value: str) -> list[dict[str, str]]:
        """ """
        types_movie = get_types_genres_countries_movie_api(value)
        return [{"field": type_movie["name"]} for type_movie in types_movie]
