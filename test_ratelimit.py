# Token bucket rate limiter implementation

import unittest
from ratelimit import RateLimiter

class TestRateLimiter(unittest.TestCase):
    def test_allow(self):
        limiter = RateLimiter(capacity=5, refill_rate=1)
        self.assertTrue(limiter.allow('key'))
        self.assertFalse(limiter.allow('key'))
        for _ in range(3):
            self.assertTrue(limiter.allow('key'))
        self.assertFalse(limiter.allow('key'))

if __name__ == '__main__':
    unittest.main()