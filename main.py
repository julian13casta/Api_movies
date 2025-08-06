from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import uvicorn

from database import engine, get_db
from models import Base, Movie
from schemas import MovieCreate, MovieResponse, MovieUpdate

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Películas",
    description="Una API completa para gestionar películas",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Bienvenido a la API de Películas"}

@app.get("/movies/", response_model=List[MovieResponse], tags=["Películas"])
async def get_movies(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtener todas las películas con paginación"""
    movies = db.query(Movie).offset(skip).limit(limit).all()
    return movies

@app.get("/movies/{movie_id}", response_model=MovieResponse, tags=["Películas"])
async def get_movie(movie_id: int, db: Session = Depends(get_db)):
    """Obtener una película por su ID"""
    movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if movie is None:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    return movie

@app.post("/movies/", response_model=MovieResponse, tags=["Películas"])
async def create_movie(movie: MovieCreate, db: Session = Depends(get_db)):
    """Crear una nueva película"""
    db_movie = Movie(**movie.dict())
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie

@app.put("/movies/{movie_id}", response_model=MovieResponse, tags=["Películas"])
async def update_movie(movie_id: int, movie: MovieUpdate, db: Session = Depends(get_db)):
    """Actualizar una película existente"""
    db_movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if db_movie is None:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    
    update_data = movie.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_movie, field, value)
    
    db.commit()
    db.refresh(db_movie)
    return db_movie

@app.delete("/movies/{movie_id}", tags=["Películas"])
async def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    """Eliminar una película"""
    db_movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if db_movie is None:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    
    db.delete(db_movie)
    db.commit()
    return {"message": "Película eliminada exitosamente"}

@app.get("/movies/search/{title}", response_model=List[MovieResponse], tags=["Películas"])
async def search_movies_by_title(title: str, db: Session = Depends(get_db)):
    """Buscar películas por título"""
    movies = db.query(Movie).filter(Movie.title.ilike(f"%{title}%")).all()
    return movies

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000) 