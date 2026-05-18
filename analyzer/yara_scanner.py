import yara

def scan_file(file_path):

    rules = yara.compile(filepath="yara_rules/malware_rules.yar")

    matches = rules.match(file_path)

    results = []

    for match in matches:
        results.append(match.rule)

    return results