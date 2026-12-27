# 901. Online Stock Span
# Difficulty: Medium
# Topic: Monotonic Stack
# Approach: Keep a stack of (price, span) with strictly decreasing prices. Pop every
#           entry priced <= the new price and add its span, so each day is pushed and
#           popped once.
# Complexity: amortized O(1) per next() call, O(n) space over n calls.
# Solved: 2026-12-27
class StockSpanner:

    def __init__(self):
        self.stack = []  # (price, span), prices strictly decreasing

    def next(self, price: int) -> int:
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span
