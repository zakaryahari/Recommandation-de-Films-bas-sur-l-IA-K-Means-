🎬 MOVIE RECOMMENDER - CHEAT SHEET 🎬

═════════════════════════════════════════════════════════════════════════════

QUICK COMMANDS

Starting the App:
cd movie-recommender
venv\Scripts\activate # Windows
source venv/bin/activate # macOS/Linux
python run.py

Load Sample Data:
python load_sample_data.py

Demo K-Means Algorithm:
python demo_kmeans.py

═════════════════════════════════════════════════════════════════════════════

DATABASE COMMANDS

Create Database:
mysql -u root -p
CREATE DATABASE movie_recommender;
EXIT;

Connect to Database:
mysql -u root -p movie_recommender

View All Movies:
SELECT \* FROM movies;

View Cluster Assignments:
SELECT id_movie, title, cluster FROM movies GROUP BY cluster;

Delete All Movies:
DELETE FROM movies;

Reset Auto Increment:
ALTER TABLE movies AUTO_INCREMENT = 1;

═════════════════════════════════════════════════════════════════════════════

API USAGE EXAMPLES

cURL Commands:

Get All Genres:
curl http://localhost:5000/api/genres

Get All Movies:
curl http://localhost:5000/api/movies

Search Movies:
curl "http://localhost:5000/api/movies/search?q=action"

Get Movie Details:
curl http://localhost:5000/api/movies/1

Get Recommendations:
curl http://localhost:5000/api/recommendations/action

Add Movie:
curl -X POST http://localhost:5000/api/movies/add \
 -H "Content-Type: application/json" \
 -d '{
"title": "New Movie",
"genre": "Action",
"year": 2025,
"rating": 8.5,
"description": "Description here",
"image": "poster.jpg"
}'

Train Model:
curl -X POST http://localhost:5000/train-model

═════════════════════════════════════════════════════════════════════════════

INSTALLATION QUICK STEPS

1. Create Env:
   python -m venv venv

2. Activate:
   venv\Scripts\activate (Windows)

3. Install Packages:
   pip install -r requirements.txt

4. Create Database:
   mysql -u root -p
   CREATE DATABASE movie_recommender;

5. Setup .env:
   Copy .env.example to .env
   Edit with your credentials

6. Load Data:
   python load_sample_data.py

7. Run:
   python run.py

═════════════════════════════════════════════════════════════════════════════

FILE EDITING GUIDE

Add New Route:
Edit: app/**init**.py
Add @app.route('/path', methods=['GET', 'POST'])

Change Database Schema:
Edit: config.py
Update Database.init_db() in app/**init**.py

Modify UI Theme:
Edit: static/css/style.css
Change color variables

Add Frontend Logic:
Edit: static/js/main.js (home)
Edit: static/js/admin.js (admin)

Update HTML Templates:
Edit: templates/index.html (home)
Edit: templates/admin.html (admin)

═════════════════════════════════════════════════════════════════════════════

COMMON ISSUES & FIXES

Error: Can't connect to MySQL
□ Check MySQL is running
□ Check username/password in .env
□ Check database exists

Error: ModuleNotFoundError
□ pip install -r requirements.txt
□ Ensure venv is activated

Error: Port 5000 already in use
□ Kill process: lsof -i :5000 (macOS)
□ Change port in run.py
□ Restart computer

Error: Database not found
□ Apply DATABASE.init_db()
□ Check MYSQL_DB in .env
□ Create database manually

Error: No movies display
□ Run load_sample_data.py
□ Check movies table in database
□ Clear browser cache

═════════════════════════════════════════════════════════════════════════════

K-MEANS ALGORITHM EXPLAINED

Steps:

1. Load movies from database
2. Extract features (genre, rating, year)
3. Normalize features
4. Initialize 4 random cluster centers
5. Assign each movie to nearest cluster
6. Recalculate cluster centers
7. Repeat until converged

Result:
Cluster 0 → Related movies group A
Cluster 1 → Related movies group B
Cluster 2 → Related movies group C
Cluster 3 → Related movies group D

When user selects genre:
→ Find cluster containing that genre
→ Show all movies in same cluster

═════════════════════════════════════════════════════════════════════════════

PROJECT STRUCTURE QUICK REFERENCE

Backend Routes:
app/**init**.py ........... All Flask routes

Database Operations:
app/database.py ........... CRUD functions

ML Algorithm:
app/clustering.py ......... K-Means model

Frontend Templates:
templates/index.html ...... Home page
templates/admin.html ...... Admin panel
templates/movie_detail.html Movie details

Styling:
static/css/style.css ...... All CSS

JavaScript:
static/js/main.js ......... Home page JS
static/js/admin.js ........ Admin JS

Configuration:
config.py ................. Settings
.env ...................... Environment vars

═════════════════════════════════════════════════════════════════════════════

FEATURE QUICK MAP

Movie Management:
✓ Add → POST /api/movies/add
✓ View → GET /api/movies
✓ Detail → GET /api/movies/<id>
✓ Update → POST /api/movies/<id>/update
✓ Delete → POST /api/movies/<id>/delete
✓ Search → GET /api/movies/search?q=query

Recommendations:
✓ By Genre → GET /api/recommendations/<genre>
✓ Similar Movies → From same cluster
✓ Train Model → POST /train-model

Admin Functions:
✓ Add movies → Admin panel form
✓ Edit movies → Click edit button
✓ Delete movies → Click delete button
✓ Train model → Click train button
✓ View clusters → See statistics

═════════════════════════════════════════════════════════════════════════════

PERFORMANCE OPTIMIZATION TIPS

Database:
□ Add INDEX on genre column
□ Add INDEX on rating column
□ Use connection pooling

Frontend:
□ Lazy load images
□ Minify CSS/JS
□ Use CDN for Bootstrap
□ Cache genre list

Backend:
□ Cache genres in memory
□ Preload K-Means model
□ Use pagination for lists
□ Implement query caching

═════════════════════════════════════════════════════════════════════════════

SECURITY CHECKLIST

Frontend:
□ Validate all inputs
□ Escape HTML in templates
□ Use HTTPS in production

Backend:
□ Use parameterized queries (done ✓)
□ Validate request data
□ Implement rate limiting
□ Add CSRF protection
□ Set secure session cookies

Database:
□ Use strong passwords
□ Limit user privileges
□ Enable SSL connections
□ Regular backups

═════════════════════════════════════════════════════════════════════════════

DEPLOYMENT SETTINGS

Development (.env):
FLASK_ENV=development
FLASK_DEBUG=True
MYSQL_HOST=localhost

Production (.env):
FLASK_ENV=production
FLASK_DEBUG=False
MYSQL_HOST=prod-mysql-server

Run in Production:
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

═════════════════════════════════════════════════════════════════════════════

USEFUL PYTHON ONE-LINERS

List all routes:
python -c "from app import app; print([str(r) for r in app.url_map.iter_rules()])"

Test database connection:
python -c "from app.database import Database; conn = Database.get_connection(); print('Connected!')"

Get all movies:
python -c "from app.database import Database; movies = Database.get_all_movies(); print(f'{len(movies)} movies found')"

═════════════════════════════════════════════════════════════════════════════

BROWSER SHORTCUTS

Home Page: http://localhost:5000/
Admin Page: http://localhost:5000/admin/movies
Movie #1: http://localhost:5000/movie/1

═════════════════════════════════════════════════════════════════════════════

GIT COMMANDS

Initialize Repository:
git init
git config user.name "Your Name"
git config user.email "your@email.com"

Track All Files:
git add .

Commit:
git commit -m "Initial project setup"

Add Remote:
git remote add origin https://github.com/user/repo.git

Push:
git branch -M main
git push -u origin main

═════════════════════════════════════════════════════════════════════════════

USEFUL LINKS

Documentation:
□ Flask: https://flask.palletsprojects.com/
□ scikit-learn: https://scikit-learn.org/
□ MySQL: https://www.mysql.com/
□ Bootstrap: https://getbootstrap.com/

Tutorials:
□ K-Means: https://scikit-learn.org/stable/modules/clustering.html
□ Flask REST: https://flask-restful.readthedocs.io/
□ jQuery: https://jquery.com/

═════════════════════════════════════════════════════════════════════════════

SAMPLE SQL QUERIES

Get movies by genre:
SELECT \* FROM movies WHERE genre LIKE '%Action%';

Get average rating:
SELECT AVG(rating) FROM movies;

Get cluster statistics:
SELECT cluster, COUNT(\*) as count, AVG(rating) as avg_rating
FROM movies GROUP BY cluster;

Find movies by year:
SELECT \* FROM movies WHERE year > 2020 ORDER BY rating DESC;

Top rated movies:
SELECT \* FROM movies ORDER BY rating DESC LIMIT 10;

═════════════════════════════════════════════════════════════════════════════

VERSION CONTROL TAGS

v1.0.0 - Initial Release

- Core functionality complete
- K-Means algorithm working
- All features implemented

╔═══════════════════════════════════════════════════════════════════════════╗
║ For detailed documentation, see: ║
║ - README.md (Full documentation) ║
║ - QUICKSTART.md (5-minute setup) ║
║ - PROJECT_STRUCTURE.md (Architecture) ║
╚═══════════════════════════════════════════════════════════════════════════╝
