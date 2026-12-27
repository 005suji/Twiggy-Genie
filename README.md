# Twiggy Genie
Run: `pip install -r requirements.txt && python app.py` then open http://localhost:8000
Chat: set LLM_API_KEY and LLM_MODEL (a tool-calling model; LLM_URL defaults to Groq).
Test token: `POST /api/eval/token` with {"diet","allergens","city","budget"}. MCP: `/mcp` with `Authorization: Bearer <token>`.
Data: the v1 dataset is in data/. ENFORCE_HOURS=false ignores open_hours (is_open is always enforced).
Evals: `python evals.py <url>`; results in eval_results.json. NOT YET RUN with a real model.
Evals: `python evals.py <url>`; results in eval_results.json. NOT YET RUN with a real model.
Evals: `python evals.py <url>`; results in eval_results.json. NOT YET RUN with a real model.
Deploy: start command `python app.py`, ONE instance.
Limits: all state is in memory (lost on restart), no database, streaming or live tracking push.
