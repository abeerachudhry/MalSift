import hashlib

def calculate_hashes(file_path):

    md5_hash = hashlib.md5()
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            md5_hash.update(chunk)
            sha256_hash.update(chunk)

    return {
        "MD5": md5_hash.hexdigest(),
        "SHA256": sha256_hash.hexdigest()
    }