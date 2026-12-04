# LeetCode 284. Peeking Iterator
# https://leetcode.com/problems/peeking-iterator/
# Accepted as Suryakant_16 on 2026-12-04 10:27:04 IST (15/15 testcases)

class PeekingIterator:
    def __init__(self, iterator):
        self._it = iterator
        self._peeked = False
        self._next = None

    def _load(self):
        if not self._peeked:
            self._next = self._it.next() if self._it.hasNext() else None
            self._peeked = True

    def peek(self):
        self._load()
        return self._next

    def next(self):
        self._load()
        val = self._next
        self._peeked = False
        self._next = None
        return val

    def hasNext(self):
        if self._peeked:
            return self._next is not None
        return self._it.hasNext()
