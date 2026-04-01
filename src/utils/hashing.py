import hashlib


def hash_query(query: str) -> str:
    """Generate a SHA256 hash of the query for cache key."""
    return hashlib.sha256(query.encode()).hexdigest()
