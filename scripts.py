import os
import re
from collections import Counter
import socket

DATA_PATH = "/home/data"
OUTPUT_PATH = "/home/data/output"
os.makedirs(OUTPUT_PATH, exist_ok=True)

def clean_text(text, split_contractions=False):
    if split_contractions:
        text = re.sub(r"'", " ", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    return text.lower().split()

def word_count(file_path, split_contractions=False):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
        words = clean_text(text, split_contractions)
        return words

# File paths
file1 = os.path.join(DATA_PATH, "IF.txt")
file2 = os.path.join(DATA_PATH, "AlwaysRememberUsThisWay.txt")

words1 = word_count(file1)
words2 = word_count(file2, split_contractions=True)

count1 = len(words1)
count2 = len(words2)
grand_total = count1 + count2

top3_file1 = Counter(words1).most_common(3)
top3_file2 = Counter(words2).most_common(3)

ip_address = socket.gethostbyname(socket.gethostname())

result_text = f"""
Word Count in IF.txt: {count1}
Word Count in AlwaysRememberUsThisWay.txt: {count2}
Grand Total Words: {grand_total}

Top 3 Words in IF.txt:
{top3_file1}

Top 3 Words in AlwaysRememberUsThisWay.txt (Contractions Split):
{top3_file2}

Container IP Address: {ip_address}
"""

with open(os.path.join(OUTPUT_PATH, "result.txt"), "w") as f:
    f.write(result_text)

# Print result to console
print(result_text)