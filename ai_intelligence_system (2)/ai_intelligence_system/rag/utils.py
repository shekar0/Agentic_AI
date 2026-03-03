import hashlib

def url_to_id(url: str):
    return hashlib.md5(url.encode()).hexdigest()