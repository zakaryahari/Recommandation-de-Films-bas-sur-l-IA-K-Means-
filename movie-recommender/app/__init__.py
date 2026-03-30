from flask import Flask, render_template, request, jsonify, redirect, url_for
import os
from config import Config
from app.database import Database
from app.clustering import MovieClusteringModel
from werkzeug.utils import secure_filename
from datetime import datetime
import requests

# Get the project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_DIR = os.path.join(PROJECT_ROOT, 'templates')
STATIC_DIR = os.path.join(PROJECT_ROOT, 'static')

app = Flask(__name__, template_folder=TEMPLATE_DIR, static_folder=STATIC_DIR)
app.config.from_object(Config)

# File upload configuration
IMAGES_DIR = os.path.join(STATIC_DIR, 'images')
os.makedirs(IMAGES_DIR, exist_ok=True)
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

# TMDB API Configuration
TMDB_API_KEY = os.getenv('TMDB_API_KEY', '')
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"

def get_movie_poster(title):
    """Fetch movie poster from TMDB API"""
    if not TMDB_API_KEY:
        return "https://via.placeholder.com/400x600?text=No+Image"

    try:
        url = f"{TMDB_BASE_URL}/search/movie"
        params = {
            "api_key": TMDB_API_KEY,
            "query": title
        }
        response = requests.get(url, params=params, timeout=5).json()

        if response.get("results") and len(response["results"]) > 0:
            poster_path = response["results"][0].get("poster_path")
            if poster_path:
                return f"{TMDB_IMAGE_BASE}{poster_path}"

        # Fallback if not found
        return f"https://via.placeholder.com/400x600?text={title.replace(' ', '+')}"

    except Exception as e:
        print(f"Error fetching poster for {title}: {e}")
        return "https://via.placeholder.com/400x600?text=Error"

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_upload_file(file):
    """Save uploaded file and return filename"""
    if not file or file.filename == '':
        return 'placeholder.jpg'

    if not allowed_file(file.filename):
        raise ValueError('Invalid file type. Allowed: PNG, JPG, JPEG, GIF, WebP')

    # Check file size
    file.seek(0, os.SEEK_END)
    file_size = file.tell()
    file.seek(0)

    if file_size > MAX_FILE_SIZE:
        raise ValueError('File too large. Maximum size: 5MB')

    # Generate unique filename
    ext = file.filename.rsplit('.', 1)[1].lower()
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"movie_{timestamp}_{secure_filename(file.filename.rsplit('.', 1)[0])}.{ext}"

    filepath = os.path.join(IMAGES_DIR, filename)
    file.save(filepath)

    return filename

# Global clustering model
clustering_model = MovieClusteringModel(n_clusters=4)

# Initialize database
Database.init_db()


@app.route('/proxy-image')
def proxy_image():
    """Proxy TMDb images through Flask (bypass CORS issues)"""
    image_url = request.args.get('url', '')

    if not image_url or not image_url.startswith('https://image.tmdb.org'):
        return '', 404

    try:
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()

        return response.content, 200, {
            'Content-Type': response.headers.get('Content-Type', 'image/jpeg'),
            'Cache-Control': 'max-age=86400'
        }
    except Exception as e:
        print(f"Error proxying image: {e}")
        return '', 404


@app.route('/movie-poster/<int:movie_id>')
def movie_poster(movie_id):
    """Generate professional SVG movie poster"""
    movie = Database.get_movie_by_id(movie_id)

    if not movie:
        return '', 404

    title = movie[1]
    genre = movie[2].split(',')[0].strip().lower()
    year = movie[3]
    rating = movie[4]

    # Color mapping by genre - movie poster style colors
    colors = {
        'action': ('linear-gradient(135deg, #1a1a2e 0%, #16213e 100%)', '#e94560'),
        'drama': ('linear-gradient(135deg, #2c003e 0%, #1a0033 100%)', '#ff99ff'),
        'comedy': ('linear-gradient(135deg, #ff6b00 0%, #ffaa00 100%)', '#ffffff'),
        'horror': ('linear-gradient(135deg, #330000 0%, #000000 100%)', '#ff0000'),
        'romance': ('linear-gradient(135deg, #d63031 0%, #e84393 100%)', '#ffffff'),
        'animation': ('linear-gradient(135deg, #00d4ff 0%, #0099ff 100%)', '#ffffff'),
        'sci-fi': ('linear-gradient(135deg, #0a3a4a 0%, #1a5a6a 100%)', '#00ffff'),
        'thriller': ('linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 100%)', '#ffff00'),
        'adventure': ('linear-gradient(135deg, #8b4513 0%, #ff6347 100%)', '#ffffff'),
        'crime': ('linear-gradient(135deg, #2f4f4f 0%, #000000 100%)', '#ffd700'),
        'family': ('linear-gradient(135deg, #ff69b4 0%, #ffb6c1 100%)', '#ffffff'),
        'fantasy': ('linear-gradient(135deg, #9370db 0%, #4b0082 100%)', '#ffff99'),
        'mystery': ('linear-gradient(135deg, #2f4f4f 0%, #556b2f 100%)', '#ffaa00'),
        'music': ('linear-gradient(135deg, #ff1493 0%, #ff69b4 100%)', '#ffffff'),
    }

    bg_color, text_color = colors.get(genre, ('linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 100%)', '#ffffff'))

    title_short = title[:30]
    stars = '⭐' * int(rating)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="280" height="420" viewBox="0 0 280 420">
        <defs>
            <style>
                .poster-bg {{ fill: url(#gradBg); }}
                .poster-title {{ font-family: 'Arial Black', Arial, sans-serif; font-size: 22px; font-weight: bold; fill: {text_color}; text-anchor: middle; }}
                .poster-year {{ font-family: Arial, sans-serif; font-size: 14px; fill: {text_color}; text-anchor: middle; opacity: 0.9; }}
                .poster-genre {{ font-family: Arial, sans-serif; font-size: 12px; fill: {text_color}; text-anchor: middle; opacity: 0.8; }}
                .poster-stars {{ font-size: 20px; text-anchor: middle; }}
                .poster-rating {{ font-family: Arial, sans-serif; font-size: 16px; font-weight: bold; fill: {text_color}; text-anchor: middle; }}
            </style>
            <defs>
                <linearGradient id="gradBg" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" style="stop-color:#000000;stop-opacity:0.3"/>
                    <stop offset="100%" style="stop-color:#ffffff;stop-opacity:0.1"/>
                </linearGradient>
            </defs>
        </defs>

        <!-- Background with gradient -->
        <rect width="280" height="420" fill="{bg_color}"/>
        <rect class="poster-bg" width="280" height="420"/>

        <!-- Border -->
        <rect x="5" y="5" width="270" height="410" fill="none" stroke="{text_color}" stroke-width="2" opacity="0.5"/>

        <!-- Movie Emoji -->
        <text x="140" y="80" font-size="48" text-anchor="middle">🎬</text>

        <!-- Title -->
        <text class="poster-title" x="140" y="140" lengthAdjust="spacingAndGlyphs" textLength="240">
            {title_short}
        </text>

        <!-- Genre -->
        <text class="poster-genre" x="140" y="165">{genre.upper()}</text>

        <!-- Divider -->
        <line x1="20" y1="180" x2="260" y2="180" stroke="{text_color}" stroke-width="1" opacity="0.5"/>

        <!-- Stars -->
        <text class="poster-stars" x="140" y="240">{stars}</text>

        <!-- Rating -->
        <text class="poster-rating" x="140" y="275">{rating}/10</text>

        <!-- Year -->
        <text class="poster-year" x="140" y="320">{year}</text>

        <!-- Bottom decoration -->
        <rect x="20" y="350" width="240" height="2" fill="{text_color}" opacity="0.6"/>
    </svg>'''

    return svg, 200, {'Content-Type': 'image/svg+xml', 'Cache-Control': 'max-age=86400'}


@app.route('/')
def index():
    """Home page"""
    movies = Database.get_all_movies()
    movie_list = [{
        'id': m[0],
        'title': m[1],
        'genre': m[2],
        'year': m[3],
        'rating': m[4],
        'description': m[5],
        'image': m[6],
        'cluster': m[7]
    } for m in movies]

    # Get unique genres for selection
    all_genres = set()
    for movie in movie_list:
        genres = [g.strip().lower() for g in movie['genre'].split(',')]
        all_genres.update(genres)

    return render_template('index.html', movies=movie_list, genres=sorted(list(all_genres)))


@app.route('/api/genres', methods=['GET'])
def get_genres():
    """Get all unique genres"""
    movies = Database.get_all_movies()
    all_genres = set()

    for m in movies:
        genres = [g.strip().lower() for g in m[2].split(',')]
        all_genres.update(genres)

    return jsonify(sorted(list(all_genres)))


@app.route('/api/movies', methods=['GET'])
def get_movies():
    """Get all movies as JSON"""
    movies = Database.get_all_movies()
    movie_list = [{
        'id': m[0],
        'title': m[1],
        'genre': m[2],
        'year': m[3],
        'rating': m[4],
        'description': m[5],
        'image': m[6],
        'cluster': m[7]
    } for m in movies]

    return jsonify(movie_list)


@app.route('/api/movies/search', methods=['GET'])
def search_movies():
    """Search movies"""
    query = request.args.get('q', '')

    if not query:
        return jsonify([])

    movies = Database.search_movies(query)
    movie_list = [{
        'id': m[0],
        'title': m[1],
        'genre': m[2],
        'year': m[3],
        'rating': m[4],
        'description': m[5],
        'image': m[6],
        'cluster': m[7]
    } for m in movies]

    return jsonify(movie_list)


@app.route('/api/movies/<int:movie_id>', methods=['GET'])
def get_movie(movie_id):
    """Get movie details"""
    movie = Database.get_movie_by_id(movie_id)

    if not movie:
        return jsonify({'error': 'Movie not found'}), 404

    return jsonify({
        'id': movie[0],
        'title': movie[1],
        'genre': movie[2],
        'year': movie[3],
        'rating': movie[4],
        'description': movie[5],
        'image': movie[6],
        'cluster': movie[7]
    })


@app.route('/api/recommendations/<genre>', methods=['GET'])
def get_recommendations(genre):
    """Get movie recommendations based on genre"""
    movies = Database.get_movies_by_genre(genre)

    if not movies:
        return jsonify({'error': 'No movies found for this genre'}), 404

    movie_list = [{
        'id': m[0],
        'title': m[1],
        'genre': m[2],
        'year': m[3],
        'rating': m[4],
        'description': m[5],
        'image': m[6],
        'cluster': m[7]
    } for m in movies]

    return jsonify(movie_list)


@app.route('/api/recommendations/multi', methods=['GET'])
def get_multi_genre_recommendations():
    """Get AI-powered recommendations based on multiple genres using K-Means clustering"""
    genres_param = request.args.get('genres', '')

    if not genres_param:
        all_movies = Database.get_all_movies()
        movie_list = [{
            'id': m[0],
            'title': m[1],
            'genre': m[2],
            'year': m[3],
            'rating': m[4],
            'description': m[5],
            'image': m[6],
            'cluster': m[7]
        } for m in all_movies]
        return jsonify({'movies': movie_list, 'matches': len(movie_list)})

    # Parse genres
    selected_genres = [g.strip().lower() for g in genres_param.split(',')]

    # Get all movies
    all_movies = Database.get_all_movies()

    # Filter movies that match ANY of the selected genres
    matching_movies = []
    for movie in all_movies:
        movie_genres = [g.strip().lower() for g in movie[2].split(',')]
        if any(genre in movie_genres for genre in selected_genres):
            matching_movies.append(movie)

    # Use K-Means to cluster and rank movies
    if len(matching_movies) > 1:
        try:
            from sklearn.feature_extraction.text import TfidfVectorizer
            from sklearn.cluster import KMeans

            # Create feature vectors from movie data (title + description)
            texts = [f"{m[1]} {m[5]}" for m in matching_movies]
            vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
            feature_vectors = vectorizer.fit_transform(texts)

            # Determine optimal clusters (min 1, max 5)
            n_clusters = min(max(1, len(matching_movies) // 5), 5)

            # Apply K-Means
            kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
            kmeans.fit(feature_vectors)

            # Sort by cluster distance (closer to centroid = better match)
            distances = kmeans.transform(feature_vectors).min(axis=1)
            sorted_indices = sorted(range(len(matching_movies)), key=lambda i: distances[i])
            sorted_movies = [matching_movies[i] for i in sorted_indices]

        except Exception as e:
            # Fallback: sort by rating if clustering fails
            sorted_movies = sorted(matching_movies, key=lambda m: m[4], reverse=True)
    else:
        sorted_movies = matching_movies

    # Convert to JSON format
    movie_list = [{
        'id': m[0],
        'title': m[1],
        'genre': m[2],
        'year': m[3],
        'rating': m[4],
        'description': m[5],
        'image': m[6],
        'cluster': m[7]
    } for m in sorted_movies]

    return jsonify({
        'movies': movie_list,
        'matches': len(movie_list),
        'genres': selected_genres,
        'total_available': len(all_movies)
    })


@app.route('/api/movies/add', methods=['POST'])
def add_movie():
    """Add a new movie"""
    try:
        # Get form data
        title = request.form.get('title')
        genre = request.form.get('genre')
        year = request.form.get('year')
        rating = request.form.get('rating')
        description = request.form.get('description')

        if not all([title, genre, year, rating]):
            return jsonify({'error': 'Missing required fields'}), 400

        try:
            year = int(year)
            rating = float(rating)
        except ValueError:
            return jsonify({'error': 'Invalid year or rating'}), 400

        # Handle image upload
        image_filename = 'placeholder.jpg'
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '':
                try:
                    image_filename = save_upload_file(file)
                except ValueError as e:
                    return jsonify({'error': str(e)}), 400

        movie_id = Database.add_movie(title, genre, year, rating, description, image_filename)

        return jsonify({
            'id': movie_id,
            'message': 'Movie added successfully',
            'image': image_filename
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/movies/<int:movie_id>/update', methods=['POST'])
def update_movie(movie_id):
    """Update a movie"""
    data = request.get_json()

    Database.update_movie(
        movie_id,
        title=data.get('title'),
        genre=data.get('genre'),
        year=data.get('year'),
        rating=data.get('rating'),
        description=data.get('description'),
        image=data.get('image')
    )

    return jsonify({'message': 'Movie updated successfully'})


@app.route('/api/movies/<int:movie_id>/delete', methods=['POST'])
def delete_movie(movie_id):
    """Delete a movie"""
    Database.delete_movie(movie_id)
    return jsonify({'message': 'Movie deleted successfully'})


@app.route('/admin/movies', methods=['GET'])
def admin_movies():
    """Admin page for managing movies"""
    movies = Database.get_all_movies()
    movie_list = [{
        'id': m[0],
        'title': m[1],
        'genre': m[2],
        'year': m[3],
        'rating': m[4],
        'description': m[5],
        'image': m[6],
        'cluster': m[7]
    } for m in movies]

    return render_template('admin.html', movies=movie_list)


@app.route('/train-model', methods=['POST'])
def train_model():
    """Train K-Means model"""
    try:
        movies = Database.get_all_movies()

        if not movies:
            return jsonify({'error': 'No movies in database'}), 400

        # Prepare data
        clustering_model.prepare_data(movies)

        # Train model
        clustering_model.train()

        # Update clusters in database
        for _, row in clustering_model.movies_df.iterrows():
            Database.update_movie(int(row['id']), cluster=int(row['cluster']))

        # Save model
        clustering_model.save_model()

        cluster_info = clustering_model.get_cluster_info()

        return jsonify({
            'message': 'Model trained successfully',
            'cluster_info': cluster_info
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/movie/<int:movie_id>')
def movie_detail(movie_id):
    """Movie detail page"""
    movie = Database.get_movie_by_id(movie_id)

    if not movie:
        return redirect(url_for('index'))

    movie_dict = {
        'id': movie[0],
        'title': movie[1],
        'genre': movie[2],
        'year': movie[3],
        'rating': movie[4],
        'description': movie[5],
        'image': movie[6],
        'cluster': movie[7]
    }

    # Get similar movies from same cluster
    similar_movies = []
    if movie[7] is not None:
        similar = Database.get_movies_by_cluster(movie[7])
        similar_movies = [{
            'id': m[0],
            'title': m[1],
            'genre': m[2],
            'year': m[3],
            'rating': m[4],
            'description': m[5],
            'image': m[6],
            'cluster': m[7]
        } for m in similar if m[0] != movie_id][:6]

    return render_template('movie_detail.html', movie=movie_dict, similar_movies=similar_movies)


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
