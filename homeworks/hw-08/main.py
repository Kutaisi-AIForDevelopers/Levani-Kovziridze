# pip install -qU langchain "langchain[openai]" langchain-tavily python-dotenv
# .env ფაილში: OPENAI_API_KEY=...  და  TAVILY_API_KEY=...  (Tavily-ს უფასო გასაღები: tavily.com)

from typing_extensions import TypedDict

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langchain_tavily import TavilySearch

from products import PRODUCTS
from prompts import SYSTEM_PROMPT

load_dotenv()

# ---------------------------------------------------------------------------
# კალათა: dictionary, გასაღები = პროდუქტის ID
# { "P004": {"id": "P004", "name": "...", "quantity": 2, "unit_price": 2399} }
# ---------------------------------------------------------------------------
cart: dict[str, dict] = {}


def _normalize_id(product_id: str) -> str:
    """' p004 ' -> 'P004'"""
    return product_id.strip().upper()


def _get_product(product_id: str) -> dict | None:
    pid = _normalize_id(product_id)
    return next((p for p in PRODUCTS if p["id"] == pid), None)


# ------------------------------- ხელსაწყოები -------------------------------

@tool
def find_product(product_id: str) -> dict | str:
    """Find a product in the store catalog by its ID (for example 'P004').
    Leading/trailing spaces are removed and letters are upper-cased.
    Returns the product data (id, name, price in GEL) or a not-found message."""
    product = _get_product(product_id)
    if product is None:
        return f"Product with ID '{_normalize_id(product_id)}' was not found in the catalog."
    return product


@tool
def search_products(query: str) -> list[dict] | str:
    """Search the store catalog by product name (case-insensitive, all words must match),
    e.g. 'iphone 16' or 'galaxy s25'. Use it when the user names a device instead of
    giving an ID. Returns the matching products with their IDs and prices."""
    words = query.lower().split()
    matches = [p for p in PRODUCTS if all(w in p["name"].lower() for w in words)]
    return matches or f"No products in the catalog match '{query}'."


@tool
def get_cart() -> dict:
    """Return all items in the cart and the total price.
    The total is calculated in code: sum of quantity * unit_price for every item.
    Always use this tool for totals instead of calculating them yourself."""
    items = []
    total = 0
    for item in cart.values():
        line_total = item["quantity"] * item["unit_price"]
        total += line_total
        items.append({**item, "line_total": line_total})
    return {
        "items": items,
        "item_count": sum(i["quantity"] for i in cart.values()),
        "total_price": total,
        "currency": "GEL",
    }


class CartItem(TypedDict):
    product_id: str
    quantity: int


@tool
def add_to_cart(items: list[CartItem]) -> dict:
    """Add one or more products to the cart in a single call.
    Each item needs 'product_id' (e.g. 'P001') and 'quantity' (a positive whole number).
    The unit price is taken from the catalog automatically. If a product is already
    in the cart, its quantity is increased."""
    added, errors = [], []
    for entry in items:
        product = _get_product(entry["product_id"])
        quantity = entry["quantity"]
        if product is None:
            errors.append(f"{entry['product_id']}: product not found")
            continue
        if quantity <= 0:
            errors.append(f"{product['id']}: quantity must be greater than 0")
            continue

        if product["id"] in cart:
            cart[product["id"]]["quantity"] += quantity
        else:
            cart[product["id"]] = {
                "id": product["id"],
                "name": product["name"],
                "quantity": quantity,
                "unit_price": product["price"],
            }
        added.append(f"{product['id']} x{quantity}")

    return {"message": "Item added" if added else "Nothing added", "added": added, "errors": errors}


@tool
def remove_from_cart(product_id: str) -> str:
    """Remove a product from the cart completely by its ID."""
    pid = _normalize_id(product_id)
    if cart.pop(pid, None) is None:
        return f"Item removed (note: {pid} was not in the cart)"
    return "Item removed"


@tool
def clear_cart() -> str:
    """Remove every item from the cart."""
    cart.clear()
    return "Cart cleared"


# ინტერნეტში ძებნა სპეციფიკაციებისთვის
web_search = TavilySearch(max_results=5, topic="general")


# ---------------------------------- აგენტი ----------------------------------

agent = create_agent(
    model="openai:gpt-6.1-sol",
    tools=[find_product, search_products, get_cart, add_to_cart,
           remove_from_cart, clear_cart, web_search],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=InMemorySaver(),  # საუბრის ისტორიას თვითონ ინახავს
)

# ერთი thread_id = ერთი საუბარი. ისტორიაში tool call-ებიც ინახება,
# ამიტომ მოდელს ახსოვს, რა მოძებნა და რა ჩადო კალათაში.
config = {"configurable": {"thread_id": "session-1"}}

if __name__ == "__main__":
    print("TechShop Assistant (გასასვლელად აკრიფე exit)\n")
    while True:
        user_input = input("user: ").strip()
        if user_input.lower() == "exit":
            break
        if not user_input:
            continue

        result = agent.invoke(
            {"messages": [{"role": "user", "content": user_input}]},
            config=config,
        )
        print("assistant:", result["messages"][-1].text, "\n")
