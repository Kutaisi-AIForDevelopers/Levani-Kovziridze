# hw-09 — Semantic search in a shop

A program that finds shop products by meaning, not by exact words or ID.
Texts are turned into vectors with OpenAI's `text-embedding-3-small` and compared with cosine similarity.

## Files
- `embeddings.py` — getting vectors and comparing them
- `search.py` — product vectors and the search
- `main.py` — checks for each task and the search loop
- `products.py` — 15 products (provided with the task)
- `requirements.txt` — libraries

## Functions
- `get_embeddings` — turns a list of texts into a list of vectors
- `cosine_similarity` — compares two vectors (written with a loop, no library)
- `build_index` — makes vectors for all 15 products in one request
- `semantic_search` — returns the 3 products closest to the question

## Task 1 result

ორივე ვექტორის სიგრძე ერთნაირია: 1536. ერთი სიტყვაც და გრძელი ტექსტიც ერთი და იმავე რაოდენობის რიცხვად იქცევა.

## Task 2 results

| ტექსტი 1 | ტექსტი 2 | ქულა |
|---|---|---|
| cheap laptop | budget notebook computer | 0.650 |
| cheap laptop | wireless headphones | 0.398 |
| cheap laptop | it will rain tomorrow | 0.102 |

ყველაზე მაღალი ქულა პირველმა წყვილმა მიიღო. ეს მოსალოდნელი იყო: სიტყვები სხვადასხვაა, აზრი კი თითქმის იგივე.

## How to run
```
pip install -r requirements.txt
```
Create a `.env` file with `OPENAI_API_KEY=your_key`, then:
```
python main.py
```
Ask questions in English. Type `exit` to stop.
If you change `build_index`, delete `vectors.json` first.
