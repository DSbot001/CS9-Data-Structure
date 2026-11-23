from Movie import Movie
from MovieCollectionNode import MovieCollectionNode


class MovieCollection:
    def __init__(self):
        self.head = None

    def isEmpty(self):
        return self.head == None

    def getNumberOfMovies(self):
        count = 0
        current = self.head
        while current != None:
            count += 1
            current = current.getNext()
        return count

    def insertMovie(self, movie):
        newNode = MovieCollectionNode(movie)
        previous = None
        current = self.head
        # walk until we reach the first movie that should come after the new one
        while current != None and movie > current.getData():
            previous = current
            current = current.getNext()

        newNode.setNext(current)
        if previous == None:
            self.head = newNode          # insert at head
        else:
            previous.setNext(newNode)    # insert in middle / at tail

    def getAllMoviesInCollection(self):
        result = ""
        current = self.head
        while current != None:
            result += current.getData().getMovieDetails() + "\n"
            current = current.getNext()
        return result

    def getMoviesByDirector(self, director):
        director = director.upper()
        result = ""
        current = self.head
        while current != None:
            if current.getData().getDirector() == director:
                result += current.getData().getMovieDetails() + "\n"
            current = current.getNext()
        return result

    def removeDirector(self, director):
        director = director.upper()
        # drop matching nodes at the front
        while self.head != None and self.head.getData().getDirector() == director:
            self.head = self.head.getNext()
        # drop matching nodes after the head
        current = self.head
        while current != None and current.getNext() != None:
            if current.getNext().getData().getDirector() == director:
                current.setNext(current.getNext().getNext())
            else:
                current = current.getNext()

    def avgDirectorRating(self, director):
        director = director.upper()
        total = 0
        count = 0
        current = self.head
        while current != None:
            movie = current.getData()
            if movie.getDirector() == director and movie.getRating() != None:
                total += movie.getRating()
                count += 1
            current = current.getNext()
        if count == 0:
            return None
        return round(total / count, 2)

    def recursiveSearchMovie(self, movieName, movieNode):
        if movieNode == None:
            return False
        if movieNode.getData().getMovieName() == movieName.upper():
            return True
        return self.recursiveSearchMovie(movieName, movieNode.getNext())
