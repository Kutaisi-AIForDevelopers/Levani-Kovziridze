# hw-09-rag — RAG bot for shop rules

A bot that answers customer questions using the shop's own documents.
It finds the 3 closest pieces of text, sends them to GPT with the question,
and answers in Georgian with the source. If the answer is not in the documents, it says so.

## Files
- `rag.py` — splitting documents, building the prompt, getting the answer
- `main.py` — checks for each task and the chat loop
- `search.py` — search by embeddings (provided with the task)
- `documents.py` — 5 shop documents (provided with the task)
- `requirements.txt` — libraries

## Functions
- `split_text` — splits text into pieces of up to 60 words
- `build_chunks` — splits all documents and saves the source of each piece (10 pieces)
- `make_prompt` — joins the found pieces and the question into one text
- `answer` — searches, builds the prompt and returns GPT's answer

## Task 3 results

| კითხვა | ბოტის პასუხი მოკლედ | წყარო |
|---|---|---|
| I dropped my phone. Is the repair free? | არა, დავარდნით გამოწვეულ დაზიანებას გარანტია არ ფარავს | Warranty |
| How much is delivery to Batumi? | 15 ლარი; 500 ლარზე მეტი შეკვეთის მიწოდება უფასოა | Delivery |
| Can I pay for a PlayStation in installments without interest? | დიახ, 3-თვიანი განვადებით, თუ შეკვეთა მინიმუმ 300 ლარია | Installments |
| Do you mount TVs on the wall? | ამის შესახებ ინფორმაცია დოკუმენტებში არ არის | — |

## How to run
```
pip install -r requirements.txt
```
Create a `.env` file with `OPENAI_API_KEY=your_key`, then:
```
python main.py
```
Ask questions in English. Type `exit` to stop.
