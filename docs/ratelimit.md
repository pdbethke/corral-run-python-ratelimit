# ratelimit

A simple token-bucket rate limiter in Python.

## Installation

To install the `ratelimit` package, use pip:

```bash
pip install ratelimit
```

## Usage

The `RateLimiter` class allows you to control access based on a token bucket algorithm. Here's how to use it:

### Example

```python
from ratelimit import RateLimiter

# Create a rate limiter with a capacity of 10 tokens and a refill rate of 2 tokens per second
rate_limiter = RateLimiter(capacity=10, refill_rate=2)

def my_function():
    if rate_limiter.allow('my_key'):
        print("Access granted!")
    else:
        print("Too many requests!")"

# Call the function multiple times to see the rate limiting in action
for _ in range(15):
    my_function()
```

## API Reference

### RateLimiter Class

#### Parameters

- `capacity` (int): The maximum number of tokens allowed.
- `refill_rate` (float): The rate at which tokens are refilled per second.

#### Methods

- `allow(key: str) -> bool`: Returns `True` if the request is allowed, otherwise `False`.

## Contributing

Contributions to this project are welcome. Please fork the repository and submit a pull request with your changes.