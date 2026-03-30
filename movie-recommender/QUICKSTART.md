# 🚀 Quick Start Guide

## 5-Minute Setup

### Prerequisites

- Python 3.8+
- MySQL Server

### Step 1: Setup

```bash
# Navigate to project
cd movie-recommender

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# or: source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Database Setup

```bash
# Start MySQL
mysql -u root -p

# In MySQL, create database
CREATE DATABASE movie_recommender;
EXIT;
```

### Step 3: Configure

```bash
# Copy environment file
copy .env.example .env
# Edit .env with your MySQL credentials

# Example .env:
# MYSQL_HOST=localhost
# MYSQL_USER=root
# MYSQL_PASSWORD=
# MYSQL_DB=movie_recommender
```

### Step 4: Load Sample Data

```bash
python load_sample_data.py
```

### Step 5: Run Application

```bash
python run.py
```

✅ Open **http://localhost:5000** in your browser!

---

## 🎬 Using the App

### 1. Add Movies (Admin Panel)

- Go to `http://localhost:5000/admin/movies`
- Fill in movie details
- Click "Add Movie"

### 2. Train AI Model

- Click "🤖 Train K-Means Model" button
- Wait for training to complete
- View cluster statistics

### 3. Get Recommendations

- Click a genre button on home page
- Browse similar movies
- Click movie for details

### 4. Search

- Use search bar to find movies
- Real-time results

---

## 🧪 Test the Algorithm

Run K-Means demo:

```bash
python demo_kmeans.py
```

See how the algorithm clusters movies!

---

## 📊 Expected Output

After loading sample data and training:

```
Cluster 0: High-rated Action films
  - Avengers, Inception, John Wick

Cluster 1: Romance/Drama films
  - The Notebook, Titanic

Cluster 2: Horror films
  - The Conjuring

Cluster 3: Mixed genre films
  - Forrest Gump, Dark Knight, Interstellar
```

---

##🔧 Troubleshooting

**MySQL Error?**

```bash
# Check MySQL is running
mysql -u root -p
# Check .env credentials
```

**Module Error?**

```bash
pip install scikit-learn pandas numpy Flask MySQLdb
```

**Port in use?**
Edit `run.py` and change port from 5000 to 5001

---

## 📚 Learn More

See `README.md` for:

- Detailed documentation
- API endpoints
- Project structure
- Deployment guide

---

**Happy Movie Watching! 🎉**
