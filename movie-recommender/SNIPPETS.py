#!/usr/bin/env python3
"""
Quick Reference: Copy-Paste Code Snippets
Ready to use in your project
"""

# ============================================================================
# SNIPPET 1: Basic Usage (Copy & Paste into any script)
# ============================================================================

"""
from tmdb_poster_fetcher import get_movie_poster

# For any movie, get real poster
poster_url = get_movie_poster("Inception", 2010)
print(poster_url)
# Result: https://image.tmdb.org/t/p/w500/8ZTVq50Ij4r0FUDd07IUDtD85F7.jpg
"""

# ============================================================================
# SNIPPET 2: Batch Processing (50+ movies)
# ============================================================================

"""
from tmdb_poster_fetcher import TMDBFetcher

movies = [
    ("The Matrix", 1999),
    ("Inception", 2010),
    ("Interstellar", 2014),
    # ... more movies
]

fetcher = TMDBFetcher()

results = []
for title, year in movies:
    poster_url = fetcher.get_poster(title, year)
    results.append((title, poster_url))

    # Show progress
    if len(results) % 10 == 0:
        print(f"Fetched {len(results)}/{len(movies)} posters")

print(f"Cached: {fetcher.get_cache_size()} movies")
"""

# ============================================================================
# SNIPPET 3: Flask Route Integration
# ============================================================================

"""
from flask import request, jsonify
from tmdb_poster_fetcher import get_movie_poster

@app.route('/api/movies/add', methods=['POST'])
def add_movie():
    '''Add movie with automatic TMDB poster'''
    try:
        title = request.form.get('title')
        year = request.form.get('year')

        # Get real poster automatically
        year_int = int(year) if year else None
        poster_url = get_movie_poster(title, year_int)

        # Save to database
        movie_id = Database.add_movie(
            title=title,
            genre=request.form.get('genre'),
            year=year,
            rating=request.form.get('rating'),
            description=request.form.get('description'),
            image=poster_url
        )

        return jsonify({
            'success': True,
            'movie_id': movie_id,
            'poster': poster_url
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500
"""

# ============================================================================
# SNIPPET 4: Update Existing Movies with Real Posters
# ============================================================================

"""
from app.database import Database
from tmdb_poster_fetcher import get_movie_poster

# Get all movies currently in database
movies = Database.get_all_movies()

print(f"Updating {len(movies)} movies with real TMDB posters...")

updated = 0
for movie in movies:
    movie_id, title, _, year, _, _, _, _ = movie

    try:
        # Fetch real poster
        poster_url = get_movie_poster(title, year)

        # Update database
        Database.update_movie(movie_id, image=poster_url)
        updated += 1

        if updated % 10 == 0:
            print(f"Updated {updated}/{len(movies)}")

    except Exception as e:
        print(f"Error updating {title}: {e}")

print(f"Done! Updated {updated} movies.")
"""

# ============================================================================
# SNIPPET 5: Error Handling (Production Ready)
# ============================================================================

"""
from tmdb_poster_fetcher import get_movie_poster

def fetch_poster_safely(title, year=None):
    '''Fetch poster with comprehensive error handling'''
    try:
        poster_url = get_movie_poster(title, year)

        # Verify it's a valid URL
        if not poster_url.startswith('http'):
            raise ValueError("Invalid URL returned")

        return poster_url

    except KeyError:
        print(f"Movie '{title}' not found in TMDB")
        return "https://via.placeholder.com/500x750?text=Not+Found"

    except Exception as e:
        print(f"Error fetching {title}: {e}")
        return "https://via.placeholder.com/500x750?text=Error"

# Usage
url = fetch_poster_safely("Any Movie Title", 2024)
"""

# ============================================================================
# SNIPPET 6: Validate Before Processing
# ============================================================================

"""
from tmdb_poster_fetcher import validate_api_key
import sys

# Check if TMDB API key is configured
if not validate_api_key():
    print("Missing TMDB_API_KEY in .env file")
    print("Get free key: https://www.themoviedb.org/settings/api")
    sys.exit(1)

# Safe to proceed with API calls
from tmdb_poster_fetcher import get_movie_poster
print("Starting poster fetch...")
"""

# ============================================================================
# SNIPPET 7: Cache Management
# ============================================================================

"""
from tmdb_poster_fetcher import TMDBFetcher

fetcher = TMDBFetcher()

# Fetch multiple movies
urls = [
    fetcher.get_poster("The Matrix", 1999),
    fetcher.get_poster("The Matrix", 1999),  # This one hits cache!
    fetcher.get_poster("Inception", 2010),
]

# Check cache effectiveness
print(f"Requests made: 3")
print(f"Cached results: {fetcher.get_cache_size()}")
print(f"Cache savings: 1 API call avoided")

# Clear cache if needed (e.g., before weekly batch)
fetcher.clear_cache()
print(f"Cache cleared, size: {fetcher.get_cache_size()}")
"""

# ============================================================================
# SNIPPET 8: Async Batch with Progress Bar
# ============================================================================

"""
from tmdb_poster_fetcher import get_movie_poster

movies = [
    ("The Shawshank Redemption", 1994),
    ("The Dark Knight", 2008),
    # ... add 98 more movies
]

print("Loading posters...")
for i, (title, year) in enumerate(movies, 1):
    poster_url = get_movie_poster(title, year)

    # Progress bar
    progress = (i / len(movies)) * 100
    bar_length = 40
    filled = int(bar_length * i / len(movies))
    bar = '█' * filled + '░' * (bar_length - filled)

    print(f"\\r[{bar}] {progress:.1f}% {i}/{len(movies)}", end='', flush=True)

print("\\n✅ Done!")
"""

# ============================================================================
# SNIPPET 9: CSV to Database with Posters
# ============================================================================

"""
import csv
from tmdb_poster_fetcher import get_movie_poster
from app.database import Database

# Read CSV file with movies
with open('movies.csv', 'r') as f:
    reader = csv.DictReader(f)

    for row in reader:
        title = row['title']
        year = int(row['year']) if row['year'] else None

        # Fetch real poster
        poster_url = get_movie_poster(title, year)

        # Add to database with poster
        Database.add_movie(
            title=title,
            genre=row['genre'],
            year=year,
            rating=float(row['rating']),
            description=row['description'],
            image=poster_url  # Real TMDB poster!
        )

print("CSV imported with real posters!")
"""

# ============================================================================
# SNIPPET 10: Testing & Verification
# ============================================================================

"""
from tmdb_poster_fetcher import get_movie_poster

# Test with known movies
test_movies = [
    ("The Matrix", 1999),
    ("Inception", 2010),
    ("The Shawshank Redemption", 1994),
]

print("Testing TMDB poster fetcher:")
for title, year in test_movies:
    url = get_movie_poster(title, year)
    is_tmdb = "image.tmdb.org" in url
    status = "✅ TMDB" if is_tmdb else "⚠️  Fallback"
    print(f"{status} - {title} ({year})")

print("\\n✅ Verification complete!")
"""

# ============================================================================
# QUICK CONFIG CHECKLIST
# ============================================================================

"""
SETUP CHECKLIST:

□ 1. Get TMDB API key:
    Visit: https://www.themoviedb.org/settings/api

□ 2. Add to .env:
    TMDB_API_KEY=your_actual_key_here

□ 3. Verify setup:
    python -c "from tmdb_poster_fetcher import validate_api_key; validate_api_key()"

□ 4. Test fetch:
    python -c "from tmdb_poster_fetcher import get_movie_poster; print(get_movie_poster('The Matrix', 1999))"

□ 5. Load movies:
    PYTHONIOENCODING=utf-8 python load_with_tmdb_posters.py

□ 6. Verify in app:
    Visit http://127.0.0.1:5000 and check posters display
"""

print(__doc__)
