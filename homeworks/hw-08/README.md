# hw-08 — TechBot (LeoTech electronics shop)

A LangChain agent that works as an online consultant for "LeoTech", an electronics shop in Kutaisi.
It finds products in the catalog, looks up specifications on the web and manages a shopping cart.
The cart is stored in memory for one session.

## Files
- `main.py` — tools, agent and chat loop
- `prompts.py` — system prompt
- `products.py` — product catalog (sample data, prices in GEL)
- `requirements.txt` — libraries
- `.env.example` — example of the `.env` file (API keys)

## Tools
- `find_product` — find a product by ID
- `search_products` — search the catalog by name
- `get_cart` — cart contents and total price (calculated in code, not by the model)
- `add_to_cart` — add one or more products in one call (price comes from the catalog)
- `remove_from_cart` — remove a product by ID
- `clear_cart` — empty the cart
- `tavily_search` — web search for specifications

## How to run
```
pip install -r requirements.txt
```
Copy `.env.example` to `.env` and add your OpenAI and Tavily keys, then:
```
python main.py
```
