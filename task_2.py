class Movies:
    def __init__(self, movies):
        self.movies = movies

    def add_movie(self):
        self.movies.append(movie)

class Comedy(Movies):
    def __init__(self, movies):
        super().__init__(movies)

    def add_movie(self):
        super().add_movie()
        return f'Комедии: {self.movies}'
    
class Drama(Movies):
    def __init__(self, movies):
        super().__init__(movies)

    def add_movie(self):
        super().add_movie()
        return f'Драма: {self.movies}'
    
movie = Comedy(['Большой куш'])
print(movie.add_movie())
movie = Drama(['Оружейный барон'])
print(movie.add_movie())