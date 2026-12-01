
import time
import copy
import hashlib

from collections import OrderedDict

from config import (
    CACHE_MAX_ENTRIES,
    CACHE_TTL_SECONDS
)


class ResponseCache:

    def __init__(
        self,
        max_entries=CACHE_MAX_ENTRIES,
        ttl_seconds=CACHE_TTL_SECONDS
    ):

        self.max_entries = max_entries

        self.ttl_seconds = ttl_seconds

        self.entries = OrderedDict()

        self.hits = 0

        self.misses = 0

    def make_key(self, query, context_version=""):

        # Preserve case and internal whitespace
        # because they may change query meaning.

        normalized = query.strip()

        payload = (
            normalized
            + "\n"
            + context_version
        )

        return hashlib.sha256(
            payload.encode("utf-8")
        ).hexdigest()

    def get(self, query, context_version=""):

        key = self.make_key(
            query,
            context_version
        )

        entry = self.entries.get(key)

        if entry is None:

            self.misses += 1

            return None

        age = time.monotonic() - entry["timestamp"]

        if age >= self.ttl_seconds:

            del self.entries[key]

            self.misses += 1

            return None

        self.entries.move_to_end(key)

        self.hits += 1

        return copy.deepcopy(entry["result"])

    def put(self, query, result, context_version=""):

        execution = result["execution"]

        estimation = result["estimation"]

        if estimation.get("high_risk"):

            return False

        if execution["status"] != "completed":

            return False

        if execution.get("accepted") is not True:

            return False

        if execution.get("budget", {}).get(
            "usage_unknown"
        ):

            return False

        volatile_keywords = [
            "today",
            "latest",
            "current",
            "right now",
            "live",
            "weather",
            "stock price",
            "breaking news"
        ]

        if any(
            word in query.lower()
            for word in volatile_keywords
        ):

            return False

        key = self.make_key(
            query,
            context_version
        )

        self.entries[key] = {
            "timestamp": time.monotonic(),
            "result": copy.deepcopy(result)
        }

        self.entries.move_to_end(key)

        while len(self.entries) > self.max_entries:

            self.entries.popitem(last=False)

        return True

    def clear(self):

        self.entries.clear()

    def get_statistics(self):

        total = self.hits + self.misses

        return {
            "hits": self.hits,
            "misses": self.misses,
            "entries": len(self.entries),
            "hit_rate": (
                round(self.hits / total, 4)
                if total else 0.0
            )
        }
