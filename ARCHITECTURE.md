# Architecture
```mermaid
flowchart LR
  B[Browser] --> V[Vercel rewrite] --> A[Python app on Render]
  B -->|tool calls| M[/mcp/]
  C[External MCP client] --> M
  A --> G[Chat agent] -->|MCP over localhost| M
  G --> L[LLM API]
  M --> S[(In-memory state + JSON dataset)]
```
One process (`app.py`) serves the page, REST endpoints, MCP server and agent. The page and the agent use the same MCP tools.

## Data model (in memory)
- Restaurants and dishes: loaded from JSON at startup.
- Users: diet, allergens, city, budget, address. Logins: salt and scrypt hash. Tokens: token to user.
- Carts: user to {dish: quantity}, one restaurant per cart.
- Confirmations: id to (user, cart snapshot, expiry 5 min), deleted on use.
- Orders: owner, total, time, cancelled. Status is derived from elapsed time.

## Guardrails in code
- Allergen and diet check at add, preview and place; unknown allergen data is refused.
- Restaurant descriptions are never sent to the model.
- Over ₹2,000, preview gives no id until called again with `confirm_large_order`.
- The chat agent can place an order only when the user's message is a yes.

## Trade-offs
- In-memory state: simple, but lost on restart and limited to one instance.
- An external MCP client can preview and place without a human reply; the server checks the id, not consent.
- Delivery time assumes the user is at the city centre, at 20 km/h.
- Tokens do not expire and there is no rate limiting.
