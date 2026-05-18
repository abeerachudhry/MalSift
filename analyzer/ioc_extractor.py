import re

def extract_iocs(strings):

    text = " ".join(strings)

    # IP addresses
    ips = re.findall(r'\b\d{1,3}(?:\.\d{1,3}){3}\b', text)

    # URLs
    urls = re.findall(r'https?://[^\s"]+', text)

    # Domains (basic)
    domains = re.findall(r'[a-zA-Z0-9.-]+\.(com|net|org|ru|pk|io)', text)

    return {
        "IPs": list(set(ips)),
        "URLs": list(set(urls)),
        "Domains": list(set(domains))
    }