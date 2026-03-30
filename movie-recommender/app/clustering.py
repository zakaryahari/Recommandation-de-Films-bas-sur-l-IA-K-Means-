import pickle
import os
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import LabelEncoder


class MovieClusteringModel:
    """K-Means clustering model for movie recommendations"""

    def __init__(self, n_clusters=4, model_path='ml_models/kmeans_model.pkl'):
        self.n_clusters = n_clusters
        self.model_path = model_path
        self.kmeans = None
        self.scaler = StandardScaler()
        self.genre_encoder = LabelEncoder()
        self.features = None
        self.movies_df = None

    def prepare_data(self, movies_data):
        """Prepare movie data for clustering

        Args:
            movies_data: List of tuples (id, title, genre, year, rating, description, image)
        """
        data = {
            'id': [m[0] for m in movies_data],
            'title': [m[1] for m in movies_data],
            'genre': [m[2] for m in movies_data],
            'year': [m[3] for m in movies_data],
            'rating': [m[4] for m in movies_data],
            'description': [m[5] for m in movies_data],
            'image': [m[6] for m in movies_data]
        }

        self.movies_df = pd.DataFrame(data)

        # Encode genres (one-hot encoding for multiple genres)
        genres_encoded = self._encode_genres(self.movies_df['genre'].tolist())

        # Create feature matrix for clustering
        X = np.column_stack([
            genres_encoded,  # Genre features
            self.movies_df['rating'].values,  # Rating
            (self.movies_df['year'].values - self.movies_df['year'].min()) /
            (self.movies_df['year'].max() - self.movies_df['year'].min()),  # Normalized year
        ])

        self.features = self.scaler.fit_transform(X)
        return self.features

    def _encode_genres(self, genres_list):
        """Convert genre strings to numeric features"""
        all_genres = set()
        for genre_str in genres_list:
            all_genres.update([g.strip().lower() for g in genre_str.split(',')])

        all_genres = sorted(list(all_genres))
        genre_mapping = {g: i for i, g in enumerate(all_genres)}

        encoded = np.zeros((len(genres_list), len(all_genres)))
        for i, genres in enumerate(genres_list):
            genre_list = [g.strip().lower() for g in genres.split(',')]
            for genre in genre_list:
                if genre in genre_mapping:
                    encoded[i, genre_mapping[genre]] = 1

        return encoded

    def train(self):
        """Train K-Means model"""
        if self.features is None:
            raise ValueError("No data prepared. Call prepare_data() first.")

        self.kmeans = KMeans(n_clusters=self.n_clusters, random_state=42, n_init=10)
        clusters = self.kmeans.fit_predict(self.features)

        self.movies_df['cluster'] = clusters
        return clusters

    def save_model(self):
        """Save trained model"""
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        with open(self.model_path, 'wb') as f:
            pickle.dump({
                'kmeans': self.kmeans,
                'scaler': self.scaler,
                'n_clusters': self.n_clusters
            }, f)

    def load_model(self):
        """Load trained model"""
        if os.path.exists(self.model_path):
            with open(self.model_path, 'rb') as f:
                data = pickle.load(f)
                self.kmeans = data['kmeans']
                self.scaler = data['scaler']
                self.n_clusters = data['n_clusters']
                return True
        return False

    def get_recommendations(self, genre, limit=6):
        """Get movie recommendations based on genre preference"""
        if self.movies_df is None or 'cluster' not in self.movies_df.columns:
            return []

        # Find cluster for the given genre
        genre_lower = genre.lower()
        movies_in_genre = self.movies_df[
            self.movies_df['genre'].str.lower().str.contains(genre_lower, na=False)
        ]

        if movies_in_genre.empty:
            return []

        # Get cluster of first movie in genre
        target_cluster = movies_in_genre.iloc[0]['cluster']

        # Get all movies in the same cluster
        recommendations = self.movies_df[self.movies_df['cluster'] == target_cluster]
        recommendations = recommendations.sort_values('rating', ascending=False)

        return recommendations.head(limit).to_dict('records')

    def get_cluster_info(self):
        """Get information about all clusters"""
        if self.movies_df is None or 'cluster' not in self.movies_df.columns:
            return {}

        cluster_info = {}
        for cluster_id in range(self.n_clusters):
            movies = self.movies_df[self.movies_df['cluster'] == cluster_id]
            cluster_info[cluster_id] = {
                'count': len(movies),
                'avg_rating': movies['rating'].mean(),
                'genres': movies['genre'].unique().tolist()
            }

        return cluster_info
