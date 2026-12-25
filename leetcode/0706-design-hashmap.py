# LeetCode 706. Design HashMap
# Difficulty: Easy
# Status: Accepted (Python3)
# Solved: Dec 25, 2026
# Pattern: Chained hash map with 1000 buckets; first attempt used a built-in dict and the judge rejected it with Restrictions Failed, so the buckets are implemented by hand.

class MyHashMap:
    def __init__(self):
        self.size = 1000
        self.buckets = [[] for _ in range(self.size)]

    def _bucket(self, key: int):
        return self.buckets[key % self.size]

    def put(self, key: int, value: int) -> None:
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key: int) -> int:
        for stored_key, stored_value in self._bucket(key):
            if stored_key == key:
                return stored_value
        return -1

    def remove(self, key: int) -> None:
        bucket = self._bucket(key)
        for index, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(index)
                return
