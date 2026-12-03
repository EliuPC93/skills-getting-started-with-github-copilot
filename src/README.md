# Multilingual Bad Words Generator

A small FastAPI app that teaches a random swear word or informal expression
from another language, with its meaning and usage explained in English.

## Features

- Ten curated expressions across nine languages, including Japanese script
- English meanings, usage notes, and approximate severity labels
- A random expression on page load and a button to request another
- A different language on each refresh or click, using the previous expression
  saved in browser session storage (when available)
- Loading and retry states; no external translation service or API key needed

Contains profanity, but no hateful slurs. Expressions are for educational use;
severity and appropriateness vary by context and region.

## Getting Started

1. Install the dependencies:

   ```
   pip install -r requirements.txt
   ```

2. Run the application:

   ```
   uvicorn src.app:app --reload
   ```

3. Open your browser and go to:
   - Generator: http://localhost:8000
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/expressions/random`                                             | Get a random expression with English learning details               |
| GET    | `/expressions/random?previous=es-mierda`                            | Get an expression in a different language from the previous entry   |
| GET    | `/activities`                                                     | Get all activities (original demo endpoint, preserved)              |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Sign up for an activity                                             |

The expression endpoint returns `id`, `language`, `language_code`, `expression`,
`meaning`, `explanation`, and `severity`. An unknown previous ID is ignored.
Responses are not cached. The curated collection lives in `src/app.py`; entries
can recur after intervening languages. Browser storage is optional: if blocked,
clicks still avoid the previous language, but page refreshes may repeat it.

## Tests

From the repository root, run `python -m pytest tests/test_expressions.py`.
