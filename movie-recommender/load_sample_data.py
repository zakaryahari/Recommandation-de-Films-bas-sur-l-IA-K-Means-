"""
Sample Data Loader Script
Populates the database with sample movies for testing
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import Database

# Sample movies data
SAMPLE_MOVIES = [
    {
        'title': 'Avengers: Endgame',
        'genre': 'Action, Adventure, Sci-Fi',
        'year': 2019,
        'rating': 8.4,
        'description': 'After the devastating events, the Avengers assemble once more to reverse Thanos\'s actions and restore balance to the universe.',
        'image': 'avengers.jpg'
    },
    {
        'title': 'The Notebook',
        'genre': 'Romance, Drama',
        'year': 2004,
        'rating': 7.8,
        'description': 'A poor yet passionate street musician falls in love with a rich young woman, and gives her a sense of freedom.',
        'image': 'notebook.jpg'
    },
    {
        'title': 'The Conjuring',
        'genre': 'Horror, Thriller',
        'year': 2013,
        'rating': 7.5,
        'description': 'Paranormal investigators work to help a family terrorized by a dark presence in their farmhouse.',
        'image': 'conjuring.jpg'
    },
    {
        'title': 'Forrest Gump',
        'genre': 'Drama',
        'year': 1994,
        'rating': 8.8,
        'description': 'The presidencies of Kennedy and Johnson unfold from the perspective of an Alabama man with an IQ of 75.',
        'image': 'forrest.jpg'
    },
    {
        'title': 'Toy Story',
        'genre': 'Animation, Comedy',
        'year': 1995,
        'rating': 8.3,
        'description': 'A cowboy doll is mistakenly thrown out the window and must team up with a space ranger to escape a neighbor\'s house.',
        'image': 'toystory.jpg'
    },
    {
        'title': 'Inception',
        'genre': 'Action, Sci-Fi, Thriller',
        'year': 2010,
        'rating': 8.8,
        'description': 'A skilled thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea.',
        'image': 'inception.jpg'
    },
    {
        'title': 'The Shawshank Redemption',
        'genre': 'Drama',
        'year': 1994,
        'rating': 9.3,
        'description': 'Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.',
        'image': 'shawshank.jpg'
    },
    {
        'title': 'Pulp Fiction',
        'genre': 'Crime, Drama',
        'year': 1994,
        'rating': 8.9,
        'description': 'The lives of two mob hitmen, a gangster\'s wife, a boxer and a pair of diner bandits intertwine in four tales of violence.',
        'image': 'pulpfiction.jpg'
    },
    {
        'title': 'The Dark Knight',
        'genre': 'Action, Crime, Drama',
        'year': 2008,
        'rating': 9.0,
        'description': 'When the menace known as the Joker wreaks havoc, Batman must accept one of the greatest tests.',
        'image': 'darkknight.jpg'
    },
    {
        'title': 'Interstellar',
        'genre': 'Adventure, Drama, Sci-Fi',
        'year': 2014,
        'rating': 8.6,
        'description': 'A team of explorers travel through a wormhole in space in an attempt to ensure humanity\'s survival.',
        'image': 'interstellar.jpg'
    },
    {
        'title': 'The Shining',
        'genre': 'Drama, Horror',
        'year': 1980,
        'rating': 8.4,
        'description': 'A family isolated in a remote hotel faces the hotel\'s dark supernatural forces when they open for the winter.',
        'image': 'shining.jpg'
    },
    {
        'title': 'Titanic',
        'genre': 'Drama, Romance',
        'year': 1997,
        'rating': 7.8,
        'description': 'Two members of the upper and lower classes fall in love aboard the ill-fated R.M.S. Titanic.',
        'image': 'titanic.jpg'
    },
    {
        'title': 'Iron Man',
        'genre': 'Action, Adventure, Sci-Fi',
        'year': 2008,
        'rating': 7.6,
        'description': 'After being held captive in an Afghan cave, billionaire engineer Tony Stark creates a unique weaponized suit of armor.',
        'image': 'ironman.jpg'
    },
    {
        'title': 'Dune',
        'genre': 'Action, Adventure, Drama, Sci-Fi',
        'year': 2021,
        'rating': 8.0,
        'description': 'Paul Atreides, a brilliant young man, travels to the dangerous planet Arrakis to ensure the future of his family.',
        'image': 'dune.jpg'
    },
    {
        'title': 'The Matrix',
        'genre': 'Action, Sci-Fi',
        'year': 1999,
        'rating': 8.7,
        'description': 'A computer programmer discovers that reality as he knows it is a simulation created by machines.',
        'image': 'matrix.jpg'
    }
]


def load_sample_data():
    """Load sample movies into database"""
    try:
        print("Initializing database...")
        Database.init_db()
        print("✅ Database initialized")

        print(f"\nLoading {len(SAMPLE_MOVIES)} sample movies...")
        for movie in SAMPLE_MOVIES:
            movie_id = Database.add_movie(
                title=movie['title'],
                genre=movie['genre'],
                year=movie['year'],
                rating=movie['rating'],
                description=movie['description'],
                image=movie['image']
            )
            print(f"✅ Added: {movie['title']} (ID: {movie_id})")

        print(f"\n✨ Successfully loaded {len(SAMPLE_MOVIES)} movies!")
        print("\n📌 Next steps:")
        print("1. Start the app: python run.py")
        print("2. Go to http://localhost:5000/admin/movies")
        print("3. Click '🤖 Train K-Means Model' button")
        print("4. Enjoy recommendations!")

    except Exception as e:
        print(f"❌ Error loading sample data: {e}")
        sys.exit(1)


if __name__ == '__main__':
    load_sample_data()
