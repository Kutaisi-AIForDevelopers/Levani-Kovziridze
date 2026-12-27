from documents import DOCUMENTS
from search import client, find_chunks

RULES = """შენ ხარ ელექტრონიკის მაღაზიის კონსულტანტი.
უპასუხე ყოველთვის ქართულად, მოკლედ და გასაგებად.
გამოიყენე მხოლოდ მოცემული კონტექსტი (Context). არაფერი მოიგონო.
თუ პასუხი კონტექსტში არ არის, თქვი, რომ ამის შესახებ ინფორმაცია მაღაზიის დოკუმენტებში არ არის, და წყარო არ მიუთითო.
თუ პასუხი კონტექსტშია, ბოლო ხაზზე მიუთითე იმ დოკუმენტის სახელი (Source), საიდანაც პასუხი აიღე, ასე: წყარო: სახელი"""


def split_text(text, size=60):
    # ამოცანა 1ა: აბრუნებს ტექსტის ნაჭრების სიას
    words = text.split()

    pieces = []
    for start in range(0, len(words), size):
        piece = words[start:start + size]
        pieces.append(" ".join(piece))
    return pieces


def build_chunks():
    # ამოცანა 1ბ: აბრუნებს ხუთივე დოკუმენტის ნაჭრებს, თითოს თავისი წყაროთი
    chunks = []
    for document in DOCUMENTS:
        for piece in split_text(document["text"]):
            chunks.append({"source": document["title"], "text": piece})
    return chunks


def make_prompt(question, found):
    # ამოცანა 2: აბრუნებს ერთ ტექსტს, სადაც ნაჭრებიც არის და კითხვაც
    prompt = "Context:\n\n"
    for chunk in found:
        prompt += "Source: " + chunk["source"] + "\n"
        prompt += chunk["text"] + "\n\n"
    prompt += "Question: " + question
    return prompt


def answer(question, chunks):
    # ამოცანა 3: აბრუნებს GPT-ის პასუხს ნაპოვნი ნაჭრების მიხედვით
    found = find_chunks(question, chunks)
    prompt = make_prompt(question, found)

    response = client.responses.create(
        model="gpt-6.1-sol",
        instructions=RULES,
        input=prompt,
    )
    return response.output_text
