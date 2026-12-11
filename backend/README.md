# Backend

FastAPI server for our restaurant POS project. For now everything is stored in memory, so the data resets every time you restart the server. That's fine for Prototype #1, we'll add a real DB later.

## How to run it

You need Python 3.11 or newer.

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open:
- http://localhost:8000/health should say `{"status":"ok"}`
- http://localhost:8000/docs has all the endpoints, you can test them right there with "Try it out"

`--reload` restarts the server every time you save a file, so you don't have to do it by hand.

Every time you open a new terminal you have to activate the venv again (`source .venv/bin/activate`), otherwise it won't find uvicorn.

## Folders

We split the code into 3 layers, same as in our UML diagram:

```
app/
  api/           controllers, they take the HTTP request
  services/      the actual logic (checks, calculations)
  repositories/  where data is stored (in memory for now)
  models/        classes from the UML (MenuItem, KitchenTask...)
  schemas/       what the JSON looks like (DTOs)
tests/
```

The rule is `api -> services -> repositories`. Please don't call a repository straight from `api`, go through a service.

`GET /menu` is done as an example that goes through all the layers, so just look at the `menu` files and copy the same structure.

## Adding a new endpoint

Say you're doing `/tasks`:

1. `models/kitchen_task.py`: the class from UML
2. `repositories/kitchen_task_repository.py`: interface + in-memory version
3. `services/kds_service.py`: the logic
4. `schemas/kitchen_task.py`: the DTO, **extend `CamelModel`, not `BaseModel`**
5. `api/tasks.py`: the router
6. in `main.py` add `app.include_router(tasks.router)`
7. at least one test in `tests/`

About naming: in Python we write `snake_case` (`gross_price`), and `CamelModel` turns it into `camelCase` in the JSON (`grossPrice`) automatically. So the frontend guys get camelCase and we don't have to think about it.

Also, prices are `Decimal`, never `float` (float loses cents). In the JSON they come out as strings like `"32.00"`, that's expected.

## Before you commit

```bash
ruff format .
ruff check .
pytest
```

If all three are fine, commit. Comments in code are in English, please.
