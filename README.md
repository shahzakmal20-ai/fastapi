# Learn FastAPI

A small project for learning [FastAPI](https://fastapi.tiangolo.com/): routes, path parameters, query parameters, request bodies and Pydantic models.

## Files

| File | What it shows |
|------|---------------|
| `main.py` | A hello-world route, reading query parameters, and a POST endpoint that takes JSON |
| `loan.py` | A Pydantic model (`student`) used to check a request body and return a grade |
| `path_p.py` | Path parameters, including two in one route, plus a first query parameter route |
| `query_p.py` | Required and optional query parameters, used to filter and limit a list of customers |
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
uvicorn path_p:app --reload  # path_p.py
uvicorn query_p:app --reload # query_p.py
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

### `path_p.py`

| Method | Path | Example |
|--------|------|---------|
| GET | `/customer/{customer_id}` | `/customer/1` |
| GET | `/models/{model_name}/customers/{customer_id}` | `/models/churn/customers/2` |
| GET | `/customers/` | `/customers/?name=Ali&age=20` (both optional) |

### `query_p.py`

| Method | Path | Example |
|--------|------|---------|
| GET | `/customerss` | `/customerss?name=Ali&age=20` (both optional) |
| GET | `/customers` | `/customers?city=Los Angeles&risk=medium&limit=1` |

For `/customers`, `city` and `risk` are required and must match exactly, including upper and lower case. `limit` is optional and defaults to 10.
