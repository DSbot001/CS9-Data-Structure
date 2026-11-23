class Movie:
    def __init__(self, movieName, director, year, rating=None):
        self.movieName = movieName.upper()
        self.director = director.upper()   # "LASTNAME, FIRSTNAME"
        self.year = year
        self.rating = rating

    def getMovieName(self):
        return self.movieName

    def getDirector(self):
        return self.director

    def getYear(self):
        return self.year

    def getRating(self):
        return self.rating

    def getMovieDetails(self):
        # director is stored "LAST, FIRST" -> display "FIRST LAST"
        parts = self.director.split(", ", 1)
        if len(parts) == 2:
            displayName = parts[1] + " " + parts[0]
        else:
            displayName = self.director
        return "{} directed by {} ({}), Rating: {}".format(
            self.movieName, displayName, self.year, self.rating)

    def _key(self):
        # order: director, then year, then movie name
        return (self.director, self.year, self.movieName)

    def __gt__(self, rhs):
        return self._key() > rhs._key()

    def __lt__(self, rhs):
        return self._key() < rhs._key()

    def __eq__(self, rhs):
        return self._key() == rhs._key()
