from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class MovieBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, description="Título de la película")
    director: str = Field(..., min_length=1, max_length=255, description="Director de la película")
    year: int = Field(..., ge=1888, le=2024, description="Año de lanzamiento")
    genre: str = Field(..., min_length=1, max_length=100, description="Género de la película")
    rating: Optional[float] = Field(default=0.0, ge=0.0, le=10.0, description="Calificación de la película (0-10)")
    description: Optional[str] = Field(default=None, max_length=1000, description="Descripción de la película")
    poster_url: Optional[str] = Field(default=None, max_length=500, description="URL del poster de la película")

class MovieCreate(MovieBase):
    pass

class MovieUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    director: Optional[str] = Field(None, min_length=1, max_length=255)
    year: Optional[int] = Field(None, ge=1888, le=2024)
    genre: Optional[str] = Field(None, min_length=1, max_length=100)
    rating: Optional[float] = Field(None, ge=0.0, le=10.0)
    description: Optional[str] = Field(None, max_length=1000)
    poster_url: Optional[str] = Field(None, max_length=500)

class MovieResponse(MovieBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True 