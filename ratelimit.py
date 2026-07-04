# Token bucket rate limiter implementation

import time
class RateLimiter:
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity
        self.last_refill_time = time.time()

    def allow(self, key):
        current_time = time.time()
        if current_time - self.last_refill_time >= 1 / self.refill_rate:
            self.tokens = min(self.capacity, self.tokens + 1)
            self.last_refill_time = current_time

        if self.tokens > 0:
            self.tokens -= 1
            return True
        else:
            return False