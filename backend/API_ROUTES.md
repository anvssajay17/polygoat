# API Routes Documentation

## Base URL
`http://localhost:8000`

## Vocabulary Routes

All vocabulary routes accept `POST` requests with body: `{ "language": "english" }`

### Pronouns
- **Endpoint**: `POST /api/vocabulary/pronouns/`
- **Controller**: `PronounsController`
- **Category**: Pronouns

### Verbs
- **Endpoint**: `POST /api/vocabulary/verbs/`
- **Controller**: `VerbsController`
- **Category**: Verbs

### Adjectives
- **Endpoint**: `POST /api/vocabulary/adjectives/`
- **Controller**: `AdjectivesController`
- **Category**: Adjectives

### Adverbs
- **Endpoint**: `POST /api/vocabulary/adverbs/`
- **Controller**: `AdverbsController`
- **Category**: Adverbs

### Prepositions
- **Endpoint**: `POST /api/vocabulary/prepositions/`
- **Controller**: `PrepositionsController`
- **Category**: Prepositions

### Articles & Determiners
- **Endpoint**: `POST /api/vocabulary/articles/`
- **Controller**: `ArticlesController`
- **Category**: Articles & Determiners

### Conjunctions
- **Endpoint**: `POST /api/vocabulary/conjunctions/`
- **Controller**: `ConjunctionsController`
- **Category**: Conjunctions

### Interjections
- **Endpoint**: `POST /api/vocabulary/interjections/`
- **Controller**: `InterjectionsController`
- **Category**: Interjections

## Functional Skills Routes

All functional skills routes accept `POST` requests with body: `{ "language": "english" }`

### Daily Life Communication
- **Endpoint**: `POST /api/functional/daily-life/`
- **Controller**: `DailyLifeController`
- **Category**: Daily Life Communication

### Travel & Transportation
- **Endpoint**: `POST /api/functional/travel/`
- **Controller**: `TravelController`
- **Category**: Travel & Transportation

### Food & Dining
- **Endpoint**: `POST /api/functional/food/`
- **Controller**: `FoodController`
- **Category**: Food & Dining

### Shopping & Payments
- **Endpoint**: `POST /api/functional/shopping/`
- **Controller**: `ShoppingController`
- **Category**: Shopping & Payments

### Workplace & Office Communication
- **Endpoint**: `POST /api/functional/workplace/`
- **Controller**: `WorkplaceController`
- **Category**: Workplace & Office Communication

### Education & Learning
- **Endpoint**: `POST /api/functional/education/`
- **Controller**: `EducationController`
- **Category**: Education & Learning

### Health & Emergencies
- **Endpoint**: `POST /api/functional/health/`
- **Controller**: `HealthController`
- **Category**: Health & Emergencies

### Social & Relationship Conversations
- **Endpoint**: `POST /api/functional/social/`
- **Controller**: `SocialController`
- **Category**: Social & Relationship Conversations

### Home & Family Situations
- **Endpoint**: `POST /api/functional/home/`
- **Controller**: `HomeController`
- **Category**: Home & Family Situations

### Technology & Online Communication
- **Endpoint**: `POST /api/functional/technology/`
- **Controller**: `TechnologyController`
- **Category**: Technology & Online Communication

## General Routes

### Root
- **Endpoint**: `GET /`
- **Description**: API information

### Health Check
- **Endpoint**: `GET /health`
- **Description**: Health check endpoint

## Project Structure

```
backend/
├── main.py
├── requirements.txt
├── app/
│   ├── __init__.py                 # App factory with all route registrations
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py             # Environment configuration
│   ├── middleware/
│   │   ├── __init__.py
│   │   └── cors.py                 # CORS middleware
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── vocabulary/
│   │   │   ├── __init__.py
│   │   │   ├── pronouns_routes.py
│   │   │   ├── verbs_routes.py
│   │   │   ├── adjectives_routes.py
│   │   │   ├── adverbs_routes.py
│   │   │   ├── prepositions_routes.py
│   │   │   ├── articles_routes.py
│   │   │   ├── conjunctions_routes.py
│   │   │   └── interjections_routes.py
│   │   └── functional/
│   │       ├── __init__.py
│   │       ├── daily_life_routes.py
│   │       ├── travel_routes.py
│   │       ├── food_routes.py
│   │       ├── shopping_routes.py
│   │       ├── workplace_routes.py
│   │       ├── education_routes.py
│   │       ├── health_routes.py
│   │       ├── social_routes.py
│   │       ├── home_routes.py
│   │       └── technology_routes.py
│   ├── controllers/
│   │   ├── __init__.py
│   │   ├── vocabulary/
│   │   │   ├── __init__.py
│   │   │   ├── pronouns_controller.py
│   │   │   ├── verbs_controller.py
│   │   │   ├── adjectives_controller.py
│   │   │   ├── adverbs_controller.py
│   │   │   ├── prepositions_controller.py
│   │   │   ├── articles_controller.py
│   │   │   ├── conjunctions_controller.py
│   │   │   └── interjections_controller.py
│   │   └── functional/
│   │       ├── __init__.py
│   │       ├── daily_life_controller.py
│   │       ├── travel_controller.py
│   │       ├── food_controller.py
│   │       ├── shopping_controller.py
│   │       ├── workplace_controller.py
│   │       ├── education_controller.py
│   │       ├── health_controller.py
│   │       ├── social_controller.py
│   │       ├── home_controller.py
│   │       └── technology_controller.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── huggingface_service.py   # Hugging Face service (stub)
│   ├── prompts/                     # (To be implemented)
│   └── utils/
│       ├── __init__.py
│       └── logger.py                # Logging utilities
```

## Next Steps

1. Implement `HuggingFaceService` with actual API calls
2. Create prompt files in `app/prompts/` directory
3. Connect controllers to load prompts and call the service
4. Update frontend to use the new individual route endpoints (if needed)


