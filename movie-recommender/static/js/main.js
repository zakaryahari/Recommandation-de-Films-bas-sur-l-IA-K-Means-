let selectedGenres = [];
let recommendationTimeout;

// Handle genre selection change - auto-update recommendations
function handleGenreChange() {
  // Get all selected genres
  const checkboxes = document.querySelectorAll('.genre-input:checked');
  selectedGenres = Array.from(checkboxes).map((cb) => cb.value);

  // Update section title
  if (selectedGenres.length === 0) {
    document.getElementById('sectionTitle').textContent = 'All Movies';
  } else {
    const genreText = selectedGenres.map((g) => g.charAt(0).toUpperCase() + g.slice(1)).join(' + ');
    document.getElementById('sectionTitle').textContent = `🤖 AI Recommendations: ${genreText}`;
  }

  // Debounce the API call (wait 500ms before calling)
  clearTimeout(recommendationTimeout);
  recommendationTimeout = setTimeout(() => {
    fetchRecommendations();
  }, 300);
}

// Fetch AI recommendations based on selected genres
function fetchRecommendations() {
  if (selectedGenres.length === 0) {
    // Load all movies
    fetch('/api/movies')
      .then((response) => response.json())
      .then((movies) => {
        displayMovies(movies);
      })
      .catch((error) => console.error('Error:', error));
  } else {
    // Get AI recommendations for selected genres
    const genresParam = selectedGenres.join(',');
    fetch(`/api/recommendations/multi?genres=${encodeURIComponent(genresParam)}`)
      .then((response) => response.json())
      .then((data) => {
        displayMovies(data.movies);
        if (data.matches) {
          console.log(`🎯 Found ${data.matches} movies matching your preferences using K-Means clustering`);
        }
      })
      .catch((error) => {
        console.error('Error fetching recommendations:', error);
        document.getElementById('moviesContainer').innerHTML =
          '<div style="grid-column: 1/-1; text-align: center; padding: 40px; color: #999;"><p>Error loading recommendations</p></div>';
      });
  }
}

// Clear all genre selections
function clearGenres() {
  document.querySelectorAll('.genre-input').forEach((cb) => (cb.checked = false));
  selectedGenres = [];
  document.getElementById('sectionTitle').textContent = 'All Movies';
  fetch('/api/movies')
    .then((response) => response.json())
    .then((movies) => {
      displayMovies(movies);
    });
}

// Search movies
function searchMovies() {
  const query = document.getElementById('searchInput').value;

  if (!query.trim()) {
    location.reload();
    return;
  }

  fetch(`/api/movies/search?q=${encodeURIComponent(query)}`)
    .then((response) => response.json())
    .then((movies) => {
      displayMovies(movies);
      document.getElementById('sectionTitle').textContent = `Search Results: "${query}"`;
    })
    .catch((error) => console.error('Error:', error));
}

// Filter movies by genre (legacy - for backward compatibility)
function filterByGenre(genre) {
  fetch(`/api/recommendations/${encodeURIComponent(genre)}`)
    .then((response) => response.json())
    .then((movies) => {
      displayMovies(movies);
      document.getElementById('sectionTitle').textContent = `${genre.charAt(0).toUpperCase() + genre.slice(1)} Movies`;
    })
    .catch((error) => {
      console.error('Error:', error);
      document.getElementById('moviesContainer').innerHTML = '<p class="text-center col-12">No movies found in this genre.</p>';
    });
}

// Display movies
function displayMovies(movies) {
  const container = document.getElementById('moviesContainer');

  if (!movies || movies.length === 0) {
    container.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 40px; color: #999;"><p>No movies found.</p></div>';
    return;
  }

  container.innerHTML = movies
    .map(
      (movie) => {
        // Handle both local and remote images
        const imageSrc = movie.image && (movie.image.startsWith('http') || movie.image.startsWith('/'))
          ? movie.image
          : `/static/images/${movie.image || 'placeholder.jpg'}`;

        return `
        <div class="movie-card">
          <div class="movie-poster">
            <img src="${imageSrc}" alt="${movie.title}" loading="lazy" onerror="this.src='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22220%22 height=%22330%22%3E%3Crect fill=%22%231e293b%22 width=%22220%22 height=%22330%22/%3E%3Ctext x=%2250%25%22 y=%2250%25%22 font-size=%2216%22 fill=%22%2394a3b8%22 text-anchor=%22middle%22 dominant-baseline=%22middle%22%3E🎬 No Image%3C/text%3E%3C/svg%3E'" />
            <div class="movie-overlay">
              <a href="/movie/${movie.id}" class="btn btn-primary">View Details</a>
            </div>
          </div>
          <div class="movie-info">
            <h5 class="movie-title">${movie.title}</h5>
            <div class="movie-meta">
              <span class="genre-badge">${movie.genre.split(', ')[0]}</span>
              <span class="year-badge">${movie.year}</span>
            </div>
            <div class="movie-rating">
              <span class="stars">${'⭐'.repeat(Math.floor(movie.rating))}</span>
              <span class="rating-num">${movie.rating}/10</span>
            </div>
          </div>
        </div>
      `;
      }
    )
    .join('');
}

// Search on Enter key
document.getElementById('searchInput')?.addEventListener('keypress', function (event) {
  if (event.key === 'Enter') {
    searchMovies();
  }
});
