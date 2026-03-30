# Movie Recommender - Project Structure

## Directory Layout

```
movie-recommender/
│
├── 📄 README.md                    # Full documentation
├── 📄 QUICKSTART.md                # Quick setup guide
├── 📄 requirements.txt             # Python dependencies
├── 📄 .env.example                 # Environment template
│
├── 🐍 run.py                       # Main entry point
├── 🐍 config.py                    # Configuration settings
├── 🐍 load_sample_data.py          # Load sample movies
├── 🐍 demo_kmeans.py               # K-Means demo script
│
├── 📁 app/                         # Flask application
│   ├── __init__.py                 # Flask app & routes
│   ├── database.py                 # Database operations
│   └── clustering.py               # K-Means algorithm
│
├── 📁 static/                      # Static files
│   ├── css/
│   │   └── style.css               # Main styling
│   ├── js/
│   │   ├── main.js                 # Frontend logic
│   │   └── admin.js                # Admin panel logic
│   ├── images/                     # Movie posters (upload here)
│   └── uploads/                    # User uploads
│
├── 📁 templates/                   # HTML templates
│   ├── index.html                  # Home page
│   ├── movie_detail.html           # Movie details page
│   ├── admin.html                  # Admin panel
│   ├── 404.html                    # Error page
│   └── 500.html                    # Error page
│
├── 📁 ml_models/                   # Trained models
│   └── kmeans_model.pkl            # Saved K-Means model
│
└── 📁 venv/                        # Virtual environment (created after setup)
```

## File Descriptions

### Root Level

| File                  | Purpose                              |
| --------------------- | ------------------------------------ |
| `run.py`              | Start the Flask application          |
| `config.py`           | Store configuration variables        |
| `load_sample_data.py` | Populate database with sample movies |
| `demo_kmeans.py`      | Demonstrate K-Means algorithm        |
| `requirements.txt`    | Python package dependencies          |
| `.env.example`        | Template for environment variables   |

### `/app` Directory

| File            | Purpose                               |
| --------------- | ------------------------------------- |
| `__init__.py`   | Flask app initialization & all routes |
| `database.py`   | MySQL database operations (CRUD)      |
| `clustering.py` | K-Means clustering model class        |

### `/static` Directory

| Folder     | Purpose                         |
| ---------- | ------------------------------- |
| `/css`     | Stylesheet for the application  |
| `/js`      | JavaScript for frontend & admin |
| `/images`  | Movie poster images             |
| `/uploads` | User uploaded files             |

### `/templates` Directory

| File                | Purpose                                    |
| ------------------- | ------------------------------------------ |
| `index.html`        | Home page with genre selection             |
| `movie_detail.html` | Individual movie details & recommendations |
| `admin.html`        | Admin panel for managing movies            |
| `404.html`          | 404 error page                             |
| `500.html`          | 500 error page                             |

### `/ml_models` Directory

- Stores saved K-Means model after training

## Data Flow

```
User Browser
    ↓
Frontend (HTML/CSS/JS)
    ↓
Flask Routes (app/__init__.py)
    ↓
Backend Logic:
  - Database (database.py)
  - K-Means Clustering (clustering.py)
    ↓
MySQL Database
```

## Key Technologies

1. **Backend**: Flask (Python web framework)
2. **Database**: MySQL (relational database)
3. **ML Algorithm**: K-Means from scikit-learn
4. **Frontend**: Bootstrap 5, Vanilla JavaScript
5. **Data Processing**: pandas, numpy

## Database Schema

### movies table

```sql
id_movie INT (Primary Key)
title VARCHAR(255)
genre VARCHAR(255)
year INT
rating FLOAT
description TEXT
image VARCHAR(255)
cluster INT (K-Means cluster assignment)
created_at TIMESTAMP
```

### users table

```sql
id_user INT (Primary Key)
name VARCHAR(255)
email VARCHAR(255)
favorite_genre VARCHAR(255)
created_at TIMESTAMP
```

## API Routes

### Public Routes

- `GET /` → Home page
- `GET /movie/<id>` → Movie detail page
- `GET /api/genres` → All genres (JSON)
- `GET /api/movies` → All movies (JSON)
- `GET /api/movies/<id>` → Movie details (JSON)
- `GET /api/movies/search?q=query` → Search results (JSON)
- `GET /api/recommendations/<genre>` → Genre recommendations (JSON)

### Admin Routes

- `GET /admin/movies` → Admin panel
- `POST /api/movies/add` → Add movie
- `POST /api/movies/<id>/update` → Update movie
- `POST /api/movies/<id>/delete` → Delete movie
- `POST /train-model` → Train K-Means model

## How to Add Features

### Add a New Movie Field

1. Update database schema: `database.py`
2. Update Flask routes: `app/__init__.py`
3. Update HTML templates: `templates/`
4. Update JavaScript: `static/js/`
5. Update K-Means features: `clustering.py`

### Improve K-Means Model

1. Edit `clustering.py` → `prepare_data()` method
2. Add new features (director, cast, budget, etc.)
3. Retrain model from admin panel

### Change UI Theme

1. Edit `static/css/style.css`
2. Modify color variables
3. Update Bootstrap overrides

## Deployment Checklist

- [ ] Set `FLASK_DEBUG=False`
- [ ] Use Gunicorn/uWSGI instead of Flask dev server
- [ ] Set up MySQL SSL connection
- [ ] Configure environment variables securely
- [ ] Enable HTTPS
- [ ] Set up database backups
- [ ] Implement user authentication
- [ ] Add rate limiting
- [ ] Set up logging

## Performance Tips

1. **Cache genres** - Cache genre list in memory
2. **Index database** - Index genre, rating columns
3. **Pagination** - Add pagination for large datasets
4. **Model caching** - Preload K-Means model on startup
5. **CDN** - Serve static files from CDN
6. **Database connection pooling** - Reuse connections

## Contributing

1. Create a feature branch
2. Make changes
3. Test thoroughly
4. Submit pull request

## Support & Resources

- **Flask**: https://flask.palletsprojects.com/
- **scikit-learn**: https://scikit-learn.org/
- **MySQL**: https://www.mysql.com/
- **Bootstrap**: https://getbootstrap.com/

---

**Last Updated**: 2026-03-28
**Version**: 1.0.0
