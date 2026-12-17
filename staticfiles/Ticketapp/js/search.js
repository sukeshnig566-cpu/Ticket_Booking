
const searchInput = document.getElementById("search");
const searchCategory = document.getElementById("searchCategory");

const movies = document.querySelectorAll(".movie");
const noResults = document.getElementById("noResults");

function searchMovies() {

    const searchValue = searchInput.value.toLowerCase().trim();
    const category = searchCategory.value;

    let visibleCount = 0;

    movies.forEach(movie => {

        const movieDetails = movie.dataset.search;

        const matchesSearch = movieDetails.includes(searchValue);

        const matchesCategory =
            category === "all" || category === "movies";

        if (matchesSearch && matchesCategory) {

            movie.style.display = "";
            visibleCount++;

        } else {

            movie.style.display = "none";

        }

    });

    noResults.style.display =
        visibleCount === 0 ? "block" : "none";
}

searchInput.addEventListener("input", searchMovies);
searchCategory.addEventListener("change", searchMovies);
