```python
# tests/test_ratelimit.py

import unittest
from ratelimit import RateLimiter
class TestRateLimiter(unittest.TestCase):
    def test_allow_initial(self):
        limiter = RateLimiter(capacity=10, refill_rate=5)
        self.assertTrue(limiter.allow('key'))

    def test_allow_after_refill(self):
        limiter = RateLimiter(capacity=10, refill_rate=5)
        for _ in range(5):
            limiter.allow('key')
        self.assertTrue(limiter.allow('key'))

    def test_deny_exceeded(self):
        limiter = RateLimiter(capacity=2, refill_rate=1)
        limiter.allow('key')
        limiter.allow('key')
        self.assertFalse(limiter.allow('key'))

if __name__ == '__main__':
    unittest.main()
```