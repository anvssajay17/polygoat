from fastapi import FastAPI
from app.config.settings import get_settings
from app.middleware.cors import setup_cors
from app.utils.logger import setup_logging

# Vocabulary routes
from app.routes.vocabulary import (
    pronouns_routes,
    verbs_routes,
    adjectives_routes,
    adverbs_routes,
    prepositions_routes,
    articles_routes,
    conjunctions_routes,
    interjections_routes
)

# Functional skills routes
from app.routes.functional import (
    daily_life_routes,
    travel_routes,
    food_routes,
    shopping_routes,
    workplace_routes,
    education_routes,
    health_routes,
    social_routes,
    home_routes,
    technology_routes
)

settings = get_settings()

def create_app() -> FastAPI:
    """
    Create and configure the FastAPI application.
    """
    app = FastAPI(
        title="Polygoat AI Language Learning API",
        description="API for language learning vocabulary and functional skills",
        version="1.0.0",
        debug=settings.DEBUG
    )
    
    # Setup logging
    setup_logging()
    
    # Setup CORS middleware
    setup_cors(app)
    
    # Register Vocabulary Routes
    app.include_router(
        pronouns_routes.router,
        prefix="/api/vocabulary/pronouns",
        tags=["Vocabulary - Pronouns"]
    )
    app.include_router(
        verbs_routes.router,
        prefix="/api/vocabulary/verbs",
        tags=["Vocabulary - Verbs"]
    )
    app.include_router(
        adjectives_routes.router,
        prefix="/api/vocabulary/adjectives",
        tags=["Vocabulary - Adjectives"]
    )
    app.include_router(
        adverbs_routes.router,
        prefix="/api/vocabulary/adverbs",
        tags=["Vocabulary - Adverbs"]
    )
    app.include_router(
        prepositions_routes.router,
        prefix="/api/vocabulary/prepositions",
        tags=["Vocabulary - Prepositions"]
    )
    app.include_router(
        articles_routes.router,
        prefix="/api/vocabulary/articles",
        tags=["Vocabulary - Articles & Determiners"]
    )
    app.include_router(
        conjunctions_routes.router,
        prefix="/api/vocabulary/conjunctions",
        tags=["Vocabulary - Conjunctions"]
    )
    app.include_router(
        interjections_routes.router,
        prefix="/api/vocabulary/interjections",
        tags=["Vocabulary - Interjections"]
    )
    
    # Register Functional Skills Routes
    app.include_router(
        daily_life_routes.router,
        prefix="/api/functional/daily-life",
        tags=["Functional Skills - Daily Life"]
    )
    app.include_router(
        travel_routes.router,
        prefix="/api/functional/travel",
        tags=["Functional Skills - Travel"]
    )
    app.include_router(
        food_routes.router,
        prefix="/api/functional/food",
        tags=["Functional Skills - Food"]
    )
    app.include_router(
        shopping_routes.router,
        prefix="/api/functional/shopping",
        tags=["Functional Skills - Shopping"]
    )
    app.include_router(
        workplace_routes.router,
        prefix="/api/functional/workplace",
        tags=["Functional Skills - Workplace"]
    )
    app.include_router(
        education_routes.router,
        prefix="/api/functional/education",
        tags=["Functional Skills - Education"]
    )
    app.include_router(
        health_routes.router,
        prefix="/api/functional/health",
        tags=["Functional Skills - Health"]
    )
    app.include_router(
        social_routes.router,
        prefix="/api/functional/social",
        tags=["Functional Skills - Social"]
    )
    app.include_router(
        home_routes.router,
        prefix="/api/functional/home",
        tags=["Functional Skills - Home"]
    )
    app.include_router(
        technology_routes.router,
        prefix="/api/functional/technology",
        tags=["Functional Skills - Technology"]
    )
    
    @app.get("/")
    async def root():
        return {
            "message": "Polygoat AI Language Learning API",
            "version": "1.0.0",
            "status": "running"
        }
    
    @app.get("/health")
    async def health_check():
        return {"status": "healthy"}
    
    return app


