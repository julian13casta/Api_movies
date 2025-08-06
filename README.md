# API de Películas

Una API completa para gestionar películas construida con FastAPI, SQLAlchemy y SQLite.

## Características

- ✅ CRUD completo de películas
- ✅ Validación de datos con Pydantic
- ✅ Base de datos SQLite
- ✅ Documentación automática con Swagger
- ✅ Búsqueda de películas por título
- ✅ Paginación en listados
- ✅ CORS habilitado

## Instalación

1. **Clonar el repositorio:**
```bash
git clone <tu-repositorio>
cd Api_Movies
```

2. **Crear entorno virtual:**
```bash
python -m venv venv
```

3. **Activar el entorno virtual:**
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

## Uso

### Ejecutar la API

```bash
python main.py
```

O usando uvicorn directamente:

```bash
uvicorn main:app --reload
```

La API estará disponible en: `http://localhost:8000`

### Documentación automática

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

## Endpoints

### Películas

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/movies/` | Obtener todas las películas (con paginación) |
| GET | `/movies/{id}` | Obtener una película por ID |
| POST | `/movies/` | Crear una nueva película |
| PUT | `/movies/{id}` | Actualizar una película |
| DELETE | `/movies/{id}` | Eliminar una película |
| GET | `/movies/search/{title}` | Buscar películas por título |

### Parámetros de consulta

- `skip`: Número de registros a omitir (paginación)
- `limit`: Número máximo de registros a retornar (máximo 100)

## Ejemplo de uso

### Crear una película

```bash
curl -X POST "http://localhost:8000/movies/" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "El Padrino",
       "director": "Francis Ford Coppola",
       "year": 1972,
       "genre": "Drama",
       "rating": 9.2,
       "description": "Una película épica sobre la familia Corleone",
       "poster_url": "https://ejemplo.com/poster.jpg"
     }'
```

### Obtener todas las películas

```bash
curl "http://localhost:8000/movies/"
```

### Buscar películas

```bash
curl "http://localhost:8000/movies/search/padrino"
```

## Estructura del proyecto

```
Api_Movies/
├── main.py          # Aplicación principal FastAPI
├── database.py      # Configuración de la base de datos
├── models.py        # Modelos de SQLAlchemy
├── schemas.py       # Esquemas de Pydantic
├── requirements.txt # Dependencias del proyecto
└── README.md       # Este archivo
```

## Base de datos

La aplicación usa SQLite como base de datos. El archivo `movies.db` se creará automáticamente en el directorio raíz cuando ejecutes la aplicación por primera vez.

## Tecnologías utilizadas

- **FastAPI**: Framework web moderno y rápido
- **SQLAlchemy**: ORM para Python
- **Pydantic**: Validación de datos
- **Uvicorn**: Servidor ASGI
- **SQLite**: Base de datos ligera

## Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. 