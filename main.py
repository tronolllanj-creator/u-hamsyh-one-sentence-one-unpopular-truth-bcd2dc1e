import os

os.makedirs('/output', exist_ok=True)

sentence = "Your 'busy' schedule is mostly procrastination disguised as productivity because the empty hours terrify you more than the work does."

if not (1 <= len(sentence) <= 200):
    raise ValueError("Sentence length must be between 1 and 200 characters")

with open('/output/entry.txt', 'w') as f:
    f.write(sentence)