from Movie import Movie
from MovieCollection import MovieCollection
from MovieCollectionNode import MovieCollectionNode


def test_movie():
    movie = Movie("City Lights", "Chaplin, Charlie", 1931)
    assert movie.getMovieName() == "CITY LIGHTS"
    assert movie.getDirector() == "CHAPLIN, CHARLIE"
    assert movie.getYear() == 1931
    assert movie.getRating() is None
    assert movie.getMovieDetails() == (
        "CITY LIGHTS directed by CHARLIE CHAPLIN (1931), Rating: None"
    )


def test_node():
    movie = Movie("Work", "Chaplin, Charlie", 1915)
    other = Movie("City Lights", "Chaplin, Charlie", 1931)
    node = MovieCollectionNode(movie)
    next_node = MovieCollectionNode(other)

    assert node.getData() is movie
    assert node.getNext() is None
    node.setData(other)
    node.setNext(next_node)
    assert node.getData() is other
    assert node.getNext() is next_node


def test_collection_order():
    collection = MovieCollection()
    assert collection.isEmpty()
    assert collection.getNumberOfMovies() == 0

    champion = Movie("The Champion", "Chaplin, Charlie", 1915)
    work = Movie("Work", "Chaplin, Charlie", 1915)
    city_lights = Movie("City Lights", "Chaplin, Charlie", 1931)
    casablanca = Movie("Casablanca", "Curtiz, Michael", 1942)
    assert casablanca > city_lights > work > champion

    for movie in (work, champion, casablanca, city_lights):
        collection.insertMovie(movie)

    assert not collection.isEmpty()
    assert collection.getNumberOfMovies() == 4
    assert collection.getAllMoviesInCollection() == (
        champion.getMovieDetails() + "\n"
        + work.getMovieDetails() + "\n"
        + city_lights.getMovieDetails() + "\n"
        + casablanca.getMovieDetails() + "\n"
    )


def test_director_queries_and_removal():
    collection = MovieCollection()
    work = Movie("Work", "Chaplin, Charlie", 1915)
    city_lights = Movie("City Lights", "Chaplin, Charlie", 1931, 9.0)
    modern_times = Movie("Modern Times", "Chaplin, Charlie", 1936, 8.9)
    casablanca = Movie("Casablanca", "Curtiz, Michael", 1942)
    for movie in (modern_times, casablanca, work, city_lights):
        collection.insertMovie(movie)

    director = "chaplin, CHARLIE"
    assert collection.getMoviesByDirector(director) == (
        work.getMovieDetails() + "\n"
        + city_lights.getMovieDetails() + "\n"
        + modern_times.getMovieDetails() + "\n"
    )
    assert collection.avgDirectorRating(director) == 8.95
    assert collection.avgDirectorRating("Curtiz, Michael") is None

    collection.removeDirector(director)
    assert collection.getMoviesByDirector(director) == ""
    assert collection.getNumberOfMovies() == 1
    assert collection.head.getData() is casablanca


def test_recursive_search():
    collection = MovieCollection()
    collection.insertMovie(Movie("Work", "Chaplin, Charlie", 1915))
    collection.insertMovie(Movie("City Lights", "Chaplin, Charlie", 1931))

    assert collection.recursiveSearchMovie("city lights", collection.head)
    assert not collection.recursiveSearchMovie("The Matrix", collection.head)
