"""
K-Means Clustering Demo
Demonstrates how the K-Means algorithm works for movie recommendations
"""

import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Sample movie data
movies_data = {
    'Film': ['Avengers', 'Titanic', 'Mask', 'Conjuring', 'John Wick', 'The Notebook',
             'Inception', 'Shawshank', 'Dark Knight', 'Interstellar'],
    'Action': [1, 0, 0, 0, 1, 0, 1, 0, 1, 0],
    'Comedy': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    'Romance': [0, 1, 0, 0, 0, 1, 0, 0, 0, 0],
    'Horror': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    'Drama': [0, 1, 0, 0, 0, 1, 1, 1, 1, 1],
    'Rating': [9, 8, 7, 8, 9, 7, 9, 9.3, 9.0, 8.6]
}

def demo_kmeans():
    """Demonstrate K-Means clustering"""

    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║     K-Means Clustering Demo for Movie Recommendations     ║
    ╚════════════════════════════════════════════════════════════╝
    """)

    # Create DataFrame
    df = pd.DataFrame(movies_data)
    print("\n📊 Sample Movie Data:")
    print(df)

    # Prepare features
    X = df[['Action', 'Comedy', 'Romance', 'Horror', 'Drama', 'Rating']]

    # Normalize features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Apply K-Means with 4 clusters
    print("\n🤖 Training K-Means with 4 clusters...")
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X_scaled)

    # Add clusters to dataframe
    df['Cluster'] = clusters

    print("\n✅ Clustering Results:")
    print(df[['Film', 'Rating', 'Cluster']])

    # Display cluster information
    print("\n📈 Cluster Information:")
    for i in range(4):
        cluster_movies = df[df['Cluster'] == i]['Film'].tolist()
        cluster_rating = df[df['Cluster'] == i]['Rating'].mean()
        print(f"\nCluster {i}:")
        print(f"  Movies: {', '.join(cluster_movies)}")
        print(f"  Average Rating: {cluster_rating:.2f}")

    # Simulate recommendation
    print("\n\n🎯 Example Recommendation:")
    user_preference = 'Action'
    action_movies = df[df['Action'] == 1]
    if not action_movies.empty:
        user_cluster = action_movies.iloc[0]['Cluster']
        recommendations = df[df['Cluster'] == user_cluster]
        print(f"\nUser selects: {user_preference}")
        print(f"Movies in cluster {user_cluster}:")
        for _, movie in recommendations.iterrows():
            print(f"  - {movie['Film']} (Rating: {movie['Rating']})")

    print("\n" + "="*60)
    print("✨ This is how recommendations work in the Movie Recommender!")
    print("="*60)

if __name__ == '__main__':
    demo_kmeans()
