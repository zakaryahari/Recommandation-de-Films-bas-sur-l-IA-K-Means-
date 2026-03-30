let currentEditId = null;
const editModal = new bootstrap.Modal(document.getElementById('editModal'));

// Image preview when file is selected
document.getElementById('imageUpload')?.addEventListener('change', function (e) {
  const file = e.target.files[0];
  const preview = document.getElementById('imagePreview');

  if (file) {
    const reader = new FileReader();
    reader.onload = function (event) {
      preview.innerHTML = `
        <div style="position: relative; width: 150px;">
          <img src="${event.target.result}" alt="Preview" style="width: 100%; border-radius: 8px; border: 1px solid #2a2a2a;" />
          <small style="color: #999; display: block; margin-top: 8px;">✓ Ready to upload: ${file.name}</small>
        </div>
      `;
    };
    reader.readAsDataURL(file);
  } else {
    preview.innerHTML = '';
  }
});

// Add movie form submission
document.getElementById('addMovieForm')?.addEventListener('submit', function (e) {
  e.preventDefault();

  const imageFile = document.getElementById('imageUpload').files[0];
  const formData = new FormData();

  formData.append('title', document.getElementById('title').value);
  formData.append('genre', document.getElementById('genre').value);
  formData.append('year', document.getElementById('year').value);
  formData.append('rating', document.getElementById('rating').value);
  formData.append('description', document.getElementById('description').value);

  if (imageFile) {
    formData.append('image', imageFile);
  } else {
    formData.append('image', 'placeholder.jpg');
  }

  fetch('/api/movies/add', {
    method: 'POST',
    body: formData,
  })
    .then((response) => response.json())
    .then((data) => {
      if (data.error) {
        alert('Error: ' + data.error);
        return;
      }
      alert('🎬 Movie added successfully!');
      document.getElementById('addMovieForm').reset();
      document.getElementById('imagePreview').innerHTML = '';
      location.reload();
    })
    .catch((error) => {
      console.error('Error:', error);
      alert('Error adding movie');
    });
});

// Edit movie
function editMovie(movieId) {
  currentEditId = movieId;

  fetch(`/api/movies/${movieId}`)
    .then((response) => response.json())
    .then((movie) => {
      document.getElementById('editTitle').value = movie.title;
      document.getElementById('editGenre').value = movie.genre;
      document.getElementById('editYear').value = movie.year;
      document.getElementById('editRating').value = movie.rating;
      document.getElementById('editDescription').value = movie.description;

      editModal.show();
    })
    .catch((error) => console.error('Error:', error));
}

// Save edit
function saveEdit() {
  const movieData = {
    title: document.getElementById('editTitle').value,
    genre: document.getElementById('editGenre').value,
    year: parseInt(document.getElementById('editYear').value),
    rating: parseFloat(document.getElementById('editRating').value),
    description: document.getElementById('editDescription').value,
  };

  fetch(`/api/movies/${currentEditId}/update`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(movieData),
  })
    .then((response) => response.json())
    .then((data) => {
      alert('Movie updated successfully!');
      editModal.hide();
      location.reload();
    })
    .catch((error) => {
      console.error('Error:', error);
      alert('Error updating movie');
    });
}

// Delete movie
function deleteMovie(movieId) {
  if (!confirm('Are you sure you want to delete this movie?')) {
    return;
  }

  fetch(`/api/movies/${movieId}/delete`, {
    method: 'POST',
  })
    .then((response) => response.json())
    .then((data) => {
      alert('Movie deleted successfully!');
      document.getElementById(`movie-${movieId}`).remove();
    })
    .catch((error) => {
      console.error('Error:', error);
      alert('Error deleting movie');
    });
}

// Train K-Means model
function trainModel() {
  const statusDiv = document.getElementById('trainStatus');

  statusDiv.innerHTML = '<div class="alert alert-info">Training model... Please wait.</div>';

  fetch('/train-model', {
    method: 'POST',
  })
    .then((response) => response.json())
    .then((data) => {
      if (data.error) {
        statusDiv.innerHTML = `<div class="alert alert-danger">Error: ${data.error}</div>`;
        return;
      }

      let clusterInfo = '<div class="alert alert-success"><strong>Model trained successfully!</strong><br>';
      clusterInfo += '<table class="table table-sm table-dark mt-2">';
      clusterInfo += '<thead><tr><th>Cluster</th><th>Movies</th><th>Avg Rating</th></tr></thead><tbody>';

      for (const [clusterId, info] of Object.entries(data.cluster_info)) {
        clusterInfo += `<tr>
                    <td>Cluster ${clusterId}</td>
                    <td>${info.count}</td>
                    <td>${info.avg_rating.toFixed(2)}</td>
                </tr>`;
      }

      clusterInfo += '</tbody></table></div>';
      statusDiv.innerHTML = clusterInfo;

      // Refresh the page to update cluster assignments
      setTimeout(() => location.reload(), 2000);
    })
    .catch((error) => {
      console.error('Error:', error);
      statusDiv.innerHTML = '<div class="alert alert-danger">Error training model</div>';
    });
}
