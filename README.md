# Ticket Router

## What it does

A small FastAPI service that routes customer support messages via `POST /route`. It accepts a JSON body with a `message` string (1–2000 characters), checks it case-insensitively against an ordered list of keyword rules (`RULES` in `main.py`), and returns the first matching `route` and the `reason` (e.g. `{"route": "refunds", "reason": "found 'refund'"}`). If nothing matches, it returns `"other"`.

## How to start it

From inside the `ticket-router` directory:

```powershell
uv run fastapi dev main.py
```

The API is available at `http://127.0.0.1:8000` and interactive docs are at `http://127.0.0.1:8000/docs`.

## What it gets wrong

- **Typo in transfers rule:** `"tranfer"` is misspelled, so messages containing `"transfer"` miss the `transfers` rule.
- **Substring matching (no word boundaries):** Short keywords match inside unrelated words — e.g. `"add"` matches `"address"` and routes it to `top-ups`.
- **First-match-wins ordering:** Messages mentioning multiple topics only match the earliest rule in `RULES` (e.g. `"I lost access to my account"` matches `cards` because of `"lost"`). Earlier keywords also shadow later ones in the same rule (e.g. `"card"` before `"new card"`, `"add"` before `"adding money to your account"`).
- **No negation or context awareness:** Phrases like `"not a refund"` still route to `refunds`.
- **Rigid phrasing:** Rules look for exact phrases like `"paying in shop"` or `"sending money to someone"`, so common wording like `"ATM"`, `"withdraw"`, or `"send money"` falls through to `"other"`.
- **Whitespace-only messages:** `"   "` passes `min_length=1` and returns `"other"` instead of being rejected.