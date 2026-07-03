import json
import random

gk_data = [
    {"input": "What is the capital of India?", "output": "New Delhi."},
    {"input": "Who is known as the Father of the Nation in India?", "output": "Mahatma Gandhi."},
    {"input": "Which planet is called the Red Planet?", "output": "Mars."},
    {"input": "What is the largest ocean on Earth?", "output": "The Pacific Ocean."},
    {"input": "Who wrote the Indian National Anthem?", "output": "Rabindranath Tagore."},
    {"input": "Which is the largest mammal?", "output": "The Blue Whale."},
    {"input": "How many continents are there?", "output": "Seven."},
    {"input": "Which gas do plants absorb?", "output": "Carbon dioxide."},
    {"input": "What is the national animal of India?", "output": "The Bengal Tiger."},
    {"input": "Who invented the telephone?", "output": "Alexander Graham Bell."},

    # ... Yahan isi format me total 100 GK questions add karo ...
]

random.shuffle(gk_data)

split = int(len(gk_data) * 0.9)

train_data = gk_data[:split]
valid_data = gk_data[split:]

with open("train.jsonl", "w", encoding="utf-8") as f:
    for item in train_data:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

with open("valid.jsonl", "w", encoding="utf-8") as f:
    for item in valid_data:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

print(f"Train samples: {len(train_data)}")
print(f"Validation samples: {len(valid_data)}")
print("Dataset created successfully!")