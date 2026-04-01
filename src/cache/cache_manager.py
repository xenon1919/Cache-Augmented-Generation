from src.cache.cache_store import load_cache, save_cache

class CacheManager:
    def __init__(self):
        self.cache = load_cache()

    def get(self, key):
        return self.cache.get(key)

    def set(self, key, value):
        self.cache[key] = value
        save_cache(self.cache)