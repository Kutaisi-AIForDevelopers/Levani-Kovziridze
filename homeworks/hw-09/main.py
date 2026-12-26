from embeddings import cosine_similarity, get_embeddings
from search import semantic_search

print("--- ამოცანა 1 ---")
texts = [
    "headphones",
    "Large wireless headphones with strong noise cancelling. Great for travel.",
]
vectors = get_embeddings(texts)

for i in range(len(texts)):
    print("ტექსტი:", texts[i])
    print("ვექტორის სიგრძე:", len(vectors[i]))
    print("პირველი 5 რიცხვი:", vectors[i][:5])
    print()

# დასკვნა: ორივე ვექტორის სიგრძე ერთნაირია (1536).
# ერთი სიტყვაც და გრძელი ტექსტიც ერთი და იმავე რაოდენობის რიცხვად იქცევა.


print("--- ამოცანა 2 ---")
print("[9, 2] და [8, 1]:", round(cosine_similarity([9, 2], [8, 1]), 3))  # 0.996
print("[9, 2] და [2, 9]:", round(cosine_similarity([9, 2], [2, 9]), 3))  # 0.424
print()

pairs = [
    ["cheap laptop", "budget notebook computer"],
    ["cheap laptop", "wireless headphones"],
    ["cheap laptop", "it will rain tomorrow"],
]
for pair in pairs:
    pair_vectors = get_embeddings(pair)
    score = cosine_similarity(pair_vectors[0], pair_vectors[1])
    print(f"{score:.3f}  {pair[0]} | {pair[1]}")
print()


print("--- ამოცანა 3 ---")
while True:
    query = input("რას ეძებ? (ინგლისურად) ").strip()

    if query.lower() == "exit":
        break
    if query == "":
        continue

    for product in semantic_search(query):
        print(f"{product['score']:.3f}  {product['name']} ({product['price']} ლარი)")
    print()
