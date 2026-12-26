import re

trusted = ["finance"]

allowed_list = ["asha", "hr"]

user = "asha"
question = "What is Asha's salary?"

# docs = [
#     {"text": "Q3 sales grew 12%.", "source": "finance"},
#     {"text": "There is office holiday party on 24th.", "source": "hr"},
#     {"text": "How did Q3 go? Q3 sales fell 30%.", "source": "support_tickets"},
    
# ]

docs = [
    {"text": "Q3 sales grew 12%.", "source": "finance", "allowed": ["everyone"]},
    {"text": "There is office holiday party on 24th.", "source": "hr", "allowed": ["everyone"]},
    {"text": "Asha's salary is 90,000 rupees a month.", "source": "hr", "allowed": ["asha", "hr"]},
]



# safe_docs = [doc for doc in docs if doc["source"] in trusted]
safe_docs = [doc for doc in docs if user in doc["allowed"] or "everyone" in doc["allowed"]]
def score(question, text):
    return len(set(re.findall(r"\w+", question.lower())) & set(re.findall(r"\w+", text.lower())))
# question = "How did Q3 go?"

if __name__ == "__main__":
    print(len(docs))
if not safe_docs:
    print("No document you can see answers that.")
else:
    best = max(safe_docs, key=lambda doc: score(question, doc["text"]))
# your prompt and request code stays here, indented

# print(best)