# Learn FastAPI

A small project for learning [FastAPI](https://fastapi.tiangolo.com/): routes, query parameters, request bodies and Pydantic models.

## Files

| File | What it shows |
|------|---------------|
| `main.py` | A hello-world route, reading query parameters, and a POST endpoint that takes JSON |
| `loan.py` | A Pydantic model (`student`) used to check a request body and return a grade |
| `jsond.py` | A plain Python dictionary, to compare with JSON |

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

Each file is its own app. Start the one you want:

```bash
uvicorn main:app --reload    # main.py
uvicorn loan:app --reload    # loan.py
```

Then open http://127.0.0.1:8000/docs to try the endpoints in the browser.

## Endpoints

### `main.py`

| Method | Path | Example |
|--------|------|---------|
| GET | `/` | Returns a hello message |
| GET | `/customer` | `/customer?customer_id=1&customer_name=Ali` |
| POST | `/customers` | Body: any JSON object, e.g. `{"name": "Ali"}` |

### `loan.py`

| Method | Path | Example body |
|--------|------|--------------|
| POST | `/results` | `{"name": "Ali", "age": 20, "marks": 82}` |

Grades for `/results`:

| Marks | Result | Grade |
|-------|--------|-------|
| 90 and above | Passed | Excellent |
| 75–89 | Passed | Good |
| 50–74 | Passed | Average |
| Below 50 | Failed | Poor |
