"""
TMDB Movie Poster Fetcher
Professional module for fetching real movie posters from The Movie Database API
Includes caching, error handling, and fallback mechanisms
"""

import os
import requests
from typing import Optional, Dict
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
TMDB_API_KEY = os.getenv('TMDB_API_KEY', '')
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"
DEFAULT_FALLBACK = "https://via.placeholder.com/500x750?text=No+Poster"
TIMEOUT = 5

# Global cache to avoid repeated API calls
_poster_cache: Dict[str, str] = {}


class TMDBFetcher:
    """Professional TMDB poster fetcher with caching and error handling"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize fetcher with optional API key override

        Args:
            api_key: TMDB API key (uses env var if not provided)
        """
        self.api_key = api_key or TMDB_API_KEY
        self.base_url = TMDB_BASE_URL
        self.image_base = TMDB_IMAGE_BASE
        self.cache = _poster_cache
        self.session = requests.Session()

    def get_poster(self, title: str, year: Optional[int] = None) -> str:
        """
        Fetch movie poster URL from TMDB API with caching

        Args:
            title: Movie title
            year: Optional release year for better matching

        Returns:
            Full poster URL or fallback if not found
        """
        # Check cache first
        cache_key = f"{title}_{year}" if year else title
        if cache_key in self.cache:
            return self.cache[cache_key]

        try:
            # Search for movie
            search_url = f"{self.base_url}/search/movie"
            params = {
                "api_key": self.api_key,
                "query": title,
            }
            if year:
                params["primary_release_year"] = year

            response = self.session.get(search_url, params=params, timeout=TIMEOUT)
            response.raise_for_status()

            data = response.json()

            # Extract poster from first result
            if data.get("results") and len(data["results"]) > 0:
                poster_path = data["results"][0].get("poster_path")

                if poster_path:
                    poster_url = f"{self.image_base}{poster_path}"
                    self.cache[cache_key] = poster_url
                    return poster_url

            # Fallback if no poster found
            fallback_url = f"{DEFAULT_FALLBACK.split('?')[0]}?text={title.replace(' ', '+')}"
            self.cache[cache_key] = fallback_url
            return fallback_url

        except requests.exceptions.Timeout:
            print(f"⚠️  TMDB API timeout for '{title}'")
            return DEFAULT_FALLBACK
        except requests.exceptions.ConnectionError:
            print(f"⚠️  Connection error while fetching poster for '{title}'")
            return DEFAULT_FALLBACK
        except requests.exceptions.HTTPError as e:
            print(f"⚠️  HTTP error {e.response.status_code} for '{title}'")
            return DEFAULT_FALLBACK
        except Exception as e:
            print(f"⚠️  Error fetching poster for '{title}': {e}")
            return DEFAULT_FALLBACK

    def clear_cache(self):
        """Clear the poster cache"""
        self.cache.clear()

    def get_cache_size(self) -> int:
        """Get number of cached posters"""
        return len(self.cache)


# Singleton instance for convenience
_fetcher = None

def init_fetcher(api_key: Optional[str] = None) -> TMDBFetcher:
    """Initialize global fetcher instance"""
    global _fetcher
    _fetcher = TMDBFetcher(api_key)
    return _fetcher

def get_movie_poster(title: str, year: Optional[int] = None) -> str:
    """
    Convenience function to get movie poster

    Args:
        title: Movie title
        year: Optional release year

    Returns:
        Full poster URL or fallback
    """
    global _fetcher
    if _fetcher is None:
        _fetcher = TMDBFetcher()
    return _fetcher.get_poster(title, year)

def validate_api_key() -> bool:
    """Check if TMDB API key is configured"""
    api_key = os.getenv('TMDB_API_KEY', '').strip()
    if not api_key:
        print("❌ TMDB_API_KEY not set in .env file")
        return False
    return True
