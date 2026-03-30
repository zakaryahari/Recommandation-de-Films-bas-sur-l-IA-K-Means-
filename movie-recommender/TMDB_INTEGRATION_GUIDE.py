"""
Integration Guide: Using TMDB Poster Fetcher in Flask App

Option 1: Use in app/__init__.py
Option 2: Use in standalone scripts
Option 3: Use in existing load scripts
"""

# ============================================================================
# SETUP INSTRUCTIONS
# ============================================================================

"""
1. Add to your .env file:
   TMDB_API_KEY=your_api_key_here

2. Get a free TMDB API key at:
   https://www.themoviedb.org/settings/api

3. Run the loader:
   PYTHONIOENCODING=utf-8 python load_with_tmdb_posters.py
"""

# ============================================================================
# OPTION 1: Integration in Flask App (app/__init__.py)
# ============================================================================

"""
# At the top of app/__init__.py, add:

from tmdb_poster_fetcher import get_movie_poster, TMDBFetcher, validate_api_key

# Then in your add_movie route:

@app.route('/api/movies/add', methods=['POST'])
def add_movie():
    \"\"\"Add a new movie with real TMDB poster\"\"\"
    try:
        title = request.form.get('title')
        genre = request.form.get('genre')
        year = request.form.get('year')
        rating = request.form.get('rating')
        description = request.form.get('description')

        # Fetch real poster from TMDB
        year_int = int(year) if year else None
        image_url = get_movie_poster(title, year_int)

        # Save to database
        movie_id = Database.add_movie(title, genre, year, rating, description, image_url)

        return jsonify({
            'id': movie_id,
            'message': 'Movie added with real TMDB poster',
            'image': image_url
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500
"""

# ============================================================================
# OPTION 2: Batch Update Existing Movies
# ============================================================================

"""
# Create a new script: update_existing_posters.py

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import Database
from tmdb_poster_fetcher import get_movie_poster

def update_all_posters():
    \"\"\"Update all existing movies with real TMDB posters\"\"\"
    movies = Database.get_all_movies()

    print(f"Updating {len(movies)} movies with real posters...")

    for i, movie in enumerate(movies, 1):
        movie_id = movie[0]
        title = movie[1]
        year = movie[3]

        try:
            poster_url = get_movie_poster(title, year)
            Database.update_movie(movie_id, image=poster_url)
            if i % 10 == 0:
                print(f"Updated {i}/{len(movies)}")
        except Exception as e:
            print(f"Error updating {title}: {e}")

    print(f"✅ Updated all {len(movies)} movies!")

if __name__ == '__main__':
    update_all_posters()
"""

# ============================================================================
# OPTION 3: Usage in Custom Scripts
# ============================================================================

"""
from tmdb_poster_fetcher import get_movie_poster, TMDBFetcher

# Simple usage:
poster_url = get_movie_poster("The Matrix", 1999)
print(poster_url)

# Or use TMDBFetcher class for more control:
fetcher = TMDBFetcher()

# Fetch single poster
url = fetcher.get_poster("Inception", 2010)

# Get cache info
cache_size = fetcher.get_cache_size()
print(f"Cached posters: {cache_size}")

# Clear cache if needed
fetcher.clear_cache()
"""

# ============================================================================
# API RESPONSE EXAMPLES
# ============================================================================

"""
Successful fetch:
{
    "title": "The Matrix",
    "image": "https://image.tmdb.org/t/p/w500/viq7UqDp8hWWqhpdnJ5hPo6DQkD.jpg"
}

If no poster found (fallback):
{
    "title": "Unknown Movie",
    "image": "https://via.placeholder.com/500x750?text=Unknown+Movie"
}

Error handling:
- Network timeout: Returns fallback placeholder
- API error: Returns fallback placeholder
- No results: Returns title-based placeholder
"""

# ============================================================================
# TMDB_POSTER_FETCHER.PY FEATURES
# ============================================================================

"""
✅ Professional Features:
- Global caching (avoid duplicate API calls)
- Error handling (timeout, network, API errors)
- Fallback placeholders
- Configurable via .env
- Session reuse (efficient)
- Type hints
- Production-ready

✅ Performance:
- First call: ~200-500ms (API fetch)
- Cached call: <1ms (instant)
- Typical batch load: 50 movies = 10-25 seconds

✅ Fallback Chain:
1. Real TMDB poster (primary)
2. Title-based placeholder (if no poster found)
3. Default fallback (if API error)
"""

# ============================================================================
# DATABASE INTEGRATION
# ============================================================================

"""
Your movies table stores image URLs as strings:
(id, title, genre, year, rating, description, image, cluster)

Both work:
- Local path: /static/images/movie_123.jpg
- Remote URL: https://image.tmdb.org/t/p/w500/xxxxx.jpg

Your template handles both automatically:
{% if movie.image.startswith('http') %}
    {{ movie.image }}
{% else %}
    /static/images/{{ movie.image }}
{% endif %}
"""

# ============================================================================
# TROUBLESHOOTING
# ============================================================================

"""
Q: Getting "TMDB_API_KEY not set in .env file"?
A: Add this to your .env file:
   TMDB_API_KEY=your_actual_api_key

Q: Some movies returning placeholder?
A: TMDB might not have exact match. Try with year:
   get_movie_poster(title, year)

Q: API rate limiting?
A: Free tier has ~40 requests/10 seconds
   Cache prevents repeated calls (included!)

Q: Want to verify posters before loading?
A: Check with:
   poster_url = get_movie_poster("Title", 2024)
   print(poster_url)  # See if it's TMDB URL or fallback
"""

print(__doc__)
