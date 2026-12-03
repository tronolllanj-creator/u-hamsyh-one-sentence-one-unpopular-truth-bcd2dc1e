import os
os.makedirs('/output', exist_ok=True)
entry = 'Your inbox is a to\u2011do list other people wrote for you.'
if len(entry) > 200:
    raise ValueError('Entry exceeds 200 characters')
with open('/output/entry.txt', 'w') as f:
    f.write(entry)