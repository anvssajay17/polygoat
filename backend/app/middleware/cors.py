from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config.settings import get_settings

def setup_cors(app: FastAPI) -> None:
    """
    Setup CORS middleware for the FastAPI application.
    In development, allows common localhost ports.
    """
    settings = get_settings()
    
    # In development, explicitly allow common localhost ports
    if settings.ENVIRONMENT == "development" or settings.DEBUG:
        # Common development ports
        allow_origins = [
            "http://localhost:5173",
            "http://localhost:5174",
            "http://localhost:5175",
            "http://localhost:3000",
            "http://localhost:3001",
            "http://127.0.0.1:5173",
            "http://127.0.0.1:5174",
            "http://127.0.0.1:5175",
            "http://127.0.0.1:3000",
            "http://127.0.0.1:3001",
        ]
        # Include configured origins from settings
        allow_origins.extend(settings.cors_origins_list)
        # Remove duplicates
        seen = set()
        allow_origins = [x for x in allow_origins if not (x in seen or seen.add(x))]
    else:
        # Production: include Render frontend URL
        allow_origins = settings.cors_origins_list + [
            "https://polygoat.onrender.com"
        ]
    
    # Add middleware with final allow_origins
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allow_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
