import math
from collections import Counter

def calculate_entropy(file_path):

    with open(file_path, "rb") as f:
        data = f.read()

    if not data:
        return 0

    counter = Counter(data)
    file_size = len(data)

    entropy = 0

    for count in counter.values():
        p = count / file_size
        entropy -= p * math.log2(p)
        

    return entropy