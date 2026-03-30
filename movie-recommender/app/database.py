import sqlite3
import os
from config import Config


class Database:
    """Database connection and operations using SQLite"""

    DB_PATH = 'movie_recommender.db'

    @staticmethod
    def get_connection():
        """Get database connection"""
        conn = sqlite3.connect(Database.DB_PATH)
        conn.row_factory = sqlite3.Row  # Return rows as dictionaries
        return conn

    @staticmethod
    def init_db():
        """Initialize database tables"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        # Create Movies table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS movies (
                id_movie INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                genre TEXT NOT NULL,
                year INTEGER,
                rating REAL,
                description TEXT,
                image TEXT,
                cluster INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Create Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id_user INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE,
                favorite_genre TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def add_movie(title, genre, year, rating, description, image=None, cluster=None):
        """Add a movie"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO movies (title, genre, year, rating, description, image, cluster)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (title, genre, year, rating, description, image, cluster))

        conn.commit()
        movie_id = cursor.lastrowid
        cursor.close()
        conn.close()

        return movie_id

    @staticmethod
    def get_all_movies():
        """Get all movies"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM movies ORDER BY rating DESC')
        movies = cursor.fetchall()

        # Convert to tuples for compatibility
        result = [tuple(m) for m in movies]

        cursor.close()
        conn.close()

        return result

    @staticmethod
    def get_movie_by_id(movie_id):
        """Get movie by ID"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM movies WHERE id_movie = ?', (movie_id,))
        movie = cursor.fetchone()

        # Convert to tuple for compatibility
        result = tuple(movie) if movie else None

        cursor.close()
        conn.close()

        return result

    @staticmethod
    def get_movies_by_genre(genre):
        """Get movies by genre"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            'SELECT * FROM movies WHERE LOWER(genre) LIKE ? ORDER BY rating DESC',
            (f'%{genre.lower()}%',)
        )
        movies = cursor.fetchall()

        # Convert to tuples for compatibility
        result = [tuple(m) for m in movies]

        cursor.close()
        conn.close()

        return result

    @staticmethod
    def get_movies_by_cluster(cluster_id):
        """Get movies by cluster"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            'SELECT * FROM movies WHERE cluster = ? ORDER BY rating DESC',
            (cluster_id,)
        )
        movies = cursor.fetchall()

        # Convert to tuples for compatibility
        result = [tuple(m) for m in movies]

        cursor.close()
        conn.close()

        return result

    @staticmethod
    def update_movie(movie_id, title=None, genre=None, year=None, rating=None,
                     description=None, image=None, cluster=None):
        """Update a movie"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        updates = []
        params = []

        if title is not None:
            updates.append('title = ?')
            params.append(title)
        if genre is not None:
            updates.append('genre = ?')
            params.append(genre)
        if year is not None:
            updates.append('year = ?')
            params.append(year)
        if rating is not None:
            updates.append('rating = ?')
            params.append(rating)
        if description is not None:
            updates.append('description = ?')
            params.append(description)
        if image is not None:
            updates.append('image = ?')
            params.append(image)
        if cluster is not None:
            updates.append('cluster = ?')
            params.append(cluster)

        params.append(movie_id)

        if updates:
            query = f"UPDATE movies SET {', '.join(updates)} WHERE id_movie = ?"
            cursor.execute(query, params)
            conn.commit()

        cursor.close()
        conn.close()

    @staticmethod
    def delete_movie(movie_id):
        """Delete a movie"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        cursor.execute('DELETE FROM movies WHERE id_movie = ?', (movie_id,))
        conn.commit()

        cursor.close()
        conn.close()

    @staticmethod
    def search_movies(query):
        """Search movies by title or genre"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT * FROM movies
            WHERE LOWER(title) LIKE ? OR LOWER(genre) LIKE ?
            ORDER BY rating DESC
        ''', (f'%{query.lower()}%', f'%{query.lower()}%'))

        movies = cursor.fetchall()

        # Convert to tuples for compatibility
        result = [tuple(m) for m in movies]

        cursor.close()
        conn.close()

        return result

    @staticmethod
    def add_user(name, email, favorite_genre=None):
        """Add a user"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO users (name, email, favorite_genre)
            VALUES (?, ?, ?)
        ''', (name, email, favorite_genre))

        conn.commit()
        user_id = cursor.lastrowid
        cursor.close()
        conn.close()

        return user_id

    @staticmethod
    def update_user(user_id, name=None, email=None, favorite_genre=None):
        """Update a user"""
        conn = Database.get_connection()
        cursor = conn.cursor()

        updates = []
        params = []

        if name is not None:
            updates.append('name = ?')
            params.append(name)
        if email is not None:
            updates.append('email = ?')
            params.append(email)
        if favorite_genre is not None:
            updates.append('favorite_genre = ?')
            params.append(favorite_genre)

        params.append(user_id)

        if updates:
            query = f"UPDATE users SET {', '.join(updates)} WHERE id_user = ?"
            cursor.execute(query, params)
            conn.commit()

        cursor.close()
        conn.close()
