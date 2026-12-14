import aiohttp
import os
import logging
from typing import List
import asyncio
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)

API_KEY = os.getenv("TMDB_API_KEY")
movies = [
    "Captain America: The First Avenger",
    "Captain Marvel",
    "Iron Man",
    "Iron Man 2",
    "The Incredible Hulk",
    "Thor",
    "The Avengers",
    "Thor: The Dark World",
    "Iron Man 3",
    "Captain America: The Winter Soldier",
    "Guardians of the Galaxy",
    "Guardians of the Galaxy Vol. 2",
    "Avengers: Age of Ultron",
    "Ant-Man",
    "Captain America: Civil War",
    "Black Widow",
    "Black Panther",
    "Spider-Man: Homecoming",
    "Doctor Strange",
    "Thor: Ragnarok",
    "Ant-Man and the Wasp",
    "Avengers: Infinity War",
    "Avengers: Endgame",
    "Spider-Man: Far From Home",
    "Black Widow",
    "Shang-Chi and the Legend of the Ten Rings",
    "Eternals",
    "Spider-Man: No Way Home",
    "Doctor Strange in the Multiverse of Madness",
    "Thor: Love and Thunder",
    "Black Panther: Wakanda Forever",
    "Ant-Man and the Wasp: Quantumania",
    "Guardians of the Galaxy Vol. 3",
    "The Marvels",
    "Deadpool & Wolverine",
    "Captain America: Brave New World",
    "Thunderbolts",
    "Fantastic Four: First Steps",
]

if not API_KEY:
    raise EnvironmentError("TMDB_API_KEY environment variable not set")

async def fetch_movie_poster(session: aiohttp.ClientSession, movie_name: str) -> str:
    """
    Fetch the movie poster URL for a given movie name.
    :param session: aiohttp ClientSession
    :param movie_name: Name of the movie
    :return: URL of the movie poster
    """
    tmdb_image_prefix = "https://image.tmdb.org/t/p/original"
    params = {
        "query": movie_name,
    }
    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    }
    url = "https://api.themoviedb.org/3/search/movie"

    async with session.get(url, params=params, headers=headers) as resp:
        if resp.status != 200:
            raise Exception(f"Unable to find the Movie - {movie_name}")

        resp_data = await resp.json()

        result = resp_data.get("results")
        if not result:
            raise Exception(f"No results found for movie - {movie_name}")
        result = result[0]


        logger.info(f"Retrieved data for movie: {movie_name} and the "
                    f"name of first result is {result.get('title')}")

        poster_path = result.get("poster_path")
        if poster_path:
            full_poster_url = f"{tmdb_image_prefix}{poster_path}"
            return full_poster_url
        else:
            raise Exception("Poster path not found")

async def retrieve_data(movie_names: List[str] ):
    """

    :param movie_names:
    :return:
    """

    try:
        async with aiohttp.ClientSession() as session:
            tasks = []
            for movie_name in movie_names:
                tasks.append(fetch_movie_poster(session, movie_name))
            results = await asyncio.gather(*tasks, return_exceptions=True)

            # Filter results and log errors
            posters = [r for r in results if isinstance(r, str)]

            with open("movie_posters.txt", "w") as f:
                f.write('\n'.join(posters))
            logger.info("Movie posters saved to movie_posters.txt")

    except Exception as e:
        logger.error(f"Error retrieving data: {e}")


def main():
    """
    Main function to retrieve data for a list of movie names.
    :return:
    """
    logger.info("Starting movie poster retrieval...")
    asyncio.run(retrieve_data(movies))
    logger.info("Movie poster retrieval completed. Saved to movie_posters.txt")





# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()
