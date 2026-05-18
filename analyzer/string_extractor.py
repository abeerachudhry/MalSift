import re

def extract_strings(file_path):

    with open(file_path, "rb") as f:
        data = f.read()

    # extract readable ASCII strings
    raw_strings = re.findall(b"[ -~]{4,}", data)

    decoded = [s.decode(errors="ignore") for s in raw_strings]

    return decoded