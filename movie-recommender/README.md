# Movie Recommender - AI-Powered Film Recommendation System

A modern web application that uses **K-Means Clustering** machine learning algorithm to recommend movies based on user preferences. The system analyzes film genres, ratings, years, and other characteristics to group similar movies together and provide intelligent recommendations.

## 🎯 Features

### 🎬 User Interface

- **Home Page** - Browse all movies with modern, responsive design
- **Genre Selection** - Choose preferred genres with beautiful UI buttons
- **Movie Search** - Real-time search for movies by title or genre
- **Movie Details** - View complete information including ratings, descriptions, and similar recommendations
- **Smart Recommendations** - Get suggestions from the same K-Means cluster

### 🧠 AI Intelligence

- **K-Means Clustering** - Groups similar movies automatically
- **Cluster Analysis** - Groups movies by: genre, rating, year, and popularity
- **Smart Recommendations** - Recommends movies from the same cluster as user preferences

### 📊 Admin Features

- **Movie Management** - Add, edit, delete movies easily
- **Model Training** - Train K-Means model on current database
- **Cluster Visualization** - View cluster assignments and statistics
- **Database Management** - Full CRUD operations

## 🛠 Tech Stack

### Frontend

- **HTML5** - Structure
- **CSS3** - Modern styling with gradients and animations
- **JavaScript (ES6+)** - Dynamic interactions
- **Bootstrap 5** - Responsive framework

### Backend

- **Python 3.8+** - Programming language
- **Flask 2.3.0** - Web framework
- **Flask-MySQLdb** - MySQL database connector

### Machine Learning

- **scikit-learn** - K-Means clustering algorithm
- **pandas** - Data manipulation
- **numpy** - Numerical computations

### Database

- **MySQL** - Data persistence
- **SQLAlchemy** - ORM (optional)

## 📋 Prerequisites

- Python 3.8 or higher
- MySQL Server running locally or remotely
- pip (Python package manager)

## 🚀 Installation & Setup

### 1. Clone/Download the Project

```bash
cd movie-recommender
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Database

```bash
# Create MySQL database
mysql -u root -p

# In MySQL prompt
CREATE DATABASE movie_recommender;
EXIT;
```

### 5. Configure Environment Variables

```bash
# Copy example file
cp .env.example .env

# Edit .env with your database credentials
```

**Example .env:**

```
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DB=movie_recommender
SECRET_KEY=your-secret-key
FLASK_ENV=development
FLASK_DEBUG=True
```

### 6. Run the Application

```bash
python run.py
```

The application will be available at: **http://localhost:5000**

## 📖 How to Use

### Adding Movies

1. Go to **Admin Panel** (`/admin/movies`)
2. Fill in the movie details:
   - Title
   - Genres (comma-separated: "Action, Thriller")
   - Year
   - Rating (0-10)
   - Description
   - Image filename
3. Click **"Add Movie"**

### Training the K-Means Model

1. Add at least 10-20 movies to the database
2. Go to **Admin Panel**
3. Click the **"🤖 Train K-Means Model"** button
4. Wait for the model to train (clusters will be assigned)
5. Check the cluster statistics displayed

### Getting Recommendations

1. On the **Home Page**, click a genre button
2. The system will show movies from the same K-Means cluster
3. Or use the **Search** feature to find specific movies

### Viewing Movie Details

1. Click any movie card to view details
2. See **Similar Movies** from the same cluster
3. View rating, year, genre, and full description

## 🧠 How K-Means Works in This System

### Algorithm Steps

```
1. Load all movies from database
2. Extract features: [genre, rating, year, popularity]
3. Normalize features using StandardScaler
4. Initialize K centers (we use K=4 clusters)
5. Assign each movie to nearest cluster
6. Recalculate cluster centers
7. Repeat until convergence
```

### Feature Engineering

The system uses these features for clustering:

- **Genre Vectors** - One-hot encoded (Action=1, Comedy=1, etc.)
- **Rating** - Raw rating score (0-10)
- **Year** - Normalized release year
- **Popularity** - Based on rating trends

### Example Clusters

After training, you might get:

- **Cluster 0** → High-rated Action/Thriller films
- **Cluster 1** → Comedy films with moderate ratings
- **Cluster 2** → Romance/Drama with varied ratings
- **Cluster 3** → Low-rated Horror/Niche films

## 📁 Project Structure

```
movie-recommender/
├── app/
│   ├── __init__.py          # Flask app and routes
│   ├── database.py          # Database operations
│   └── clustering.py        # K-Means model
├── static/
│   ├── css/
│   │   └── style.css       # Styling
│   ├── js/
│   │   ├── main.js         # Frontend JS
│   │   └── admin.js        # Admin JS
│   ├── images/             # Movie posters
│   └── uploads/            # User uploads
├── templates/
│   ├── index.html          # Home page
│   ├── movie_detail.html   # Movie details
│   ├── admin.html          # Admin panel
│   ├── 404.html            # Error page
│   └── 500.html            # Error page
├── ml_models/              # Trained models
├── config.py               # Configuration
├── requirements.txt        # Dependencies
├── .env.example           # Environment template
└── run.py                 # Entry point
```

## 🔧 Configuration

### Database Tables

**movies**

```sql
CREATE TABLE movies (
    id_movie INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    genre VARCHAR(255) NOT NULL,
    year INT,
    rating FLOAT,
    description TEXT,
    image VARCHAR(255),
    cluster INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**users**

```sql
CREATE TABLE users (
    id_user INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE,
    favorite_genre VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 📊 Sample Data

Insert sample movies to test the system:

```sql
INSERT INTO movies (title, genre, year, rating, description, image) VALUES
('Avengers: Endgame', 'Action, Adventure', 2019, 8.4, 'Epic superhero film...', 'avengers.jpg'),
('The Notebook', 'Romance, Drama', 2004, 7.8, 'Romantic drama film...', 'notebook.jpg'),
('The Conjuring', 'Horror, Thriller', 2013, 7.5, 'Supernatural horror...', 'conjuring.jpg'),
('Forrest Gump', 'Drama', 1994, 8.8, 'Life drama film...', 'forrest.jpg'),
('Toy Story', 'Animation, Comedy', 1995, 8.3, 'Animated adventure...', 'toystory.jpg');
```

## 🎨 API Endpoints

### Public APIs

- `GET /` - Home page
- `GET /api/genres` - Get all genres
- `GET /api/movies` - Get all movies
- `GET /api/movies/search?q=query` - Search movies
- `GET /api/movies/<id>` - Get movie details
- `GET /api/recommendations/<genre>` - Get recommendations

### Admin APIs

- `POST /api/movies/add` - Add new movie
- `POST /api/movies/<id>/update` - Update movie
- `POST /api/movies/<id>/delete` - Delete movie
- `POST /train-model` - Train K-Means model
- `GET /admin/movies` - Admin panel

## 🐛 Troubleshooting

### MySQL Connection Error

```
Error: Can't connect to MySQL server
```

**Solution:**

- Ensure MySQL is running: `mysql -u root -p`
- Check credentials in `.env` file
- Verify database name exists

### Module Import Error

```
ModuleNotFoundError: No module named 'sklearn'
```

**Solution:**

```bash
pip install scikit-learn
```

### Port Already in Use

```
Error: Address already in use
```

**Solution:**

```bash
# Change port in run.py or:
python run.py --port 5001
```

## 📈 Performance Optimization

- **Caching** - Cache genre list and movie data
- **Indexing** - Index genre and rating columns in MySQL
- **Pagination** - Implement pagination for large movie lists
- **Model Caching** - Save trained model to disk

## 🔐 Security Considerations

- Validate all user inputs
- Sanitize SQL queries (using parameterized queries)
- Use HTTPS in production
- Implement user authentication
- Add CSRF protection
- Set secure MySQL passwords

## 📚 Learning Resources

- **K-Means Clustering**: https://scikit-learn.org/stable/modules/clustering.html#k-means
- **Flask Documentation**: https://flask.palletsprojects.com/
- **MySQL Tutorial**: https://www.mysqltutorial.org/
- **Machine Learning Guide**: https://scikit-learn.org/stable/user_guide.html

## 🚀 Deployment

### Production Checklist

- [ ] Set `FLASK_DEBUG=False`
- [ ] Use a production WSGI server (Gunicorn, uWSGI)
- [ ] Configure proper database backups
- [ ] Enable HTTPS
- [ ] Set strong database passwords
- [ ] Use environment variables for secrets

### Deploy with Gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 👨‍💻 Developer Notes

### Adding New Features

1. Update database schema if needed
2. Create backend routes in `app/__init__.py`
3. Add frontend components in templates
4. Update styling in `static/css/style.css`
5. Add JavaScript functionality if needed

### Improving Recommendations

- Add more features to K-Means (director, cast, budget)
- Implement user ratings for better personalization
- Use collaborative filtering
- Apply dimensionality reduction (PCA, t-SNE)

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork and submit pull requests!

## 📞 Support

For issues or questions, please create an issue in the repository.

---

**Built with ❤️ using Flask, Python, and Machine Learning**

**Version**: 1.0.0
**Last Updated**: 2026-03-28
