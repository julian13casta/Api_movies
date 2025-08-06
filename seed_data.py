from database import SessionLocal
from models import Movie

def seed_database():
    """Poblar la base de datos con películas de ejemplo"""
    db = SessionLocal()
    
    # Lista de películas de ejemplo
    sample_movies = [
        {
            "title": "El Padrino",
            "director": "Francis Ford Coppola",
            "year": 1972,
            "genre": "Drama",
            "rating": 9.2,
            "description": "Una película épica sobre la familia Corleone y el mundo del crimen organizado en Nueva York.",
            "poster_url": "https://ejemplo.com/padrino.jpg"
        },
        {
            "title": "Pulp Fiction",
            "director": "Quentin Tarantino",
            "year": 1994,
            "genre": "Crimen",
            "rating": 8.9,
            "description": "Historias entrelazadas de criminales en Los Ángeles.",
            "poster_url": "https://ejemplo.com/pulp-fiction.jpg"
        },
        {
            "title": "El Señor de los Anillos: La Comunidad del Anillo",
            "director": "Peter Jackson",
            "year": 2001,
            "genre": "Fantasía",
            "rating": 8.8,
            "description": "La primera parte de la trilogía épica basada en la obra de J.R.R. Tolkien.",
            "poster_url": "https://ejemplo.com/lotr.jpg"
        },
        {
            "title": "Forrest Gump",
            "director": "Robert Zemeckis",
            "year": 1994,
            "genre": "Drama",
            "rating": 8.8,
            "description": "La vida de un hombre simple que vive eventos históricos importantes.",
            "poster_url": "https://ejemplo.com/forrest-gump.jpg"
        },
        {
            "title": "Matrix",
            "director": "Lana y Lilly Wachowski",
            "year": 1999,
            "genre": "Ciencia Ficción",
            "rating": 8.7,
            "description": "Un programador descubre que la realidad es una simulación computarizada.",
            "poster_url": "https://ejemplo.com/matrix.jpg"
        },
        {
            "title": "Titanic",
            "director": "James Cameron",
            "year": 1997,
            "genre": "Romance",
            "rating": 7.9,
            "description": "Una historia de amor a bordo del famoso transatlántico.",
            "poster_url": "https://ejemplo.com/titanic.jpg"
        },
        {
            "title": "El Rey León",
            "director": "Roger Allers, Rob Minkoff",
            "year": 1994,
            "genre": "Animación",
            "rating": 8.5,
            "description": "La historia de Simba, un joven león que debe enfrentar su destino.",
            "poster_url": "https://ejemplo.com/lion-king.jpg"
        },
        {
            "title": "Jurassic Park",
            "director": "Steven Spielberg",
            "year": 1993,
            "genre": "Aventura",
            "rating": 8.5,
            "description": "Un parque temático con dinosaurios clonados se convierte en una pesadilla.",
            "poster_url": "https://ejemplo.com/jurassic-park.jpg"
        }
    ]
    
    try:
        # Verificar si ya hay datos
        existing_movies = db.query(Movie).count()
        if existing_movies > 0:
            print(f"La base de datos ya tiene {existing_movies} películas. No se agregarán datos de ejemplo.")
            return
        
        # Agregar películas de ejemplo
        for movie_data in sample_movies:
            movie = Movie(**movie_data)
            db.add(movie)
        
        db.commit()
        print(f"Se agregaron {len(sample_movies)} películas de ejemplo a la base de datos.")
        
    except Exception as e:
        print(f"Error al poblar la base de datos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database() 