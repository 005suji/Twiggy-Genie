# Twiggy Genie
Food ordering on the provided dataset (120 restaurants, 3,000 dishes) through a web app, an MCP server and a chat agent.

## Setup
Python 3.10+. `pip install -r requirements.txt`, set the variables in `.env.example` as environment variables (the file is not loaded automatically), then `python app.py`.
The live demo runs on Render, served through a Vercel rewrite, with `ENFORCE_HOURS=false` (opening hours ignored; `is_open:false` is still enforced).

## Test login
`demo@twiggy.test` / `demo12345` (vegetarian, peanut allergy, Bengaluru).

## Test token and MCP
`POST /api/eval/token` with `{"diet":"veg","allergens":["peanut"],"city":"Bengaluru","budget":500}` returns `{"token":"..."}`.
MCP endpoint: `/mcp` (Streamable HTTP), header `Authorization: Bearer <token>`.
Tools: search_restaurants, get_menu, add_to_cart, view_cart, preview_order, place_order, track_order, cancel_order.

## Feature status
Checked locally during development: sign-up, cart, order and log out in a browser; missing token rejected on `/mcp`; another user cannot use a confirmation id or see an order; a confirmation id cannot be reused; diet and nut allergy refusals.
Built but not verified: multi-turn chat edits, clarifying question, over ₹2,000 check, voice input, Jain rules, prompt injection tests.
Not built: database, automated test suite, streaming replies, pushed live tracking (the page polls instead).

## Evals
`python evals.py <url>` runs the sample intents. A partial run on the live app completed 4 of 40 intents: 2 passed (3, 4), 2 failed (1, 2), with no allergen, diet or budget violations recorded. It then stopped because the model could not be reached. The required 25 intents have not been run.

## AI usage log
Claude (Anthropic) wrote the application code, web page, eval script and these documents from the brief. The author deployed it on Render and Vercel, configured the model key and tested it by hand.
