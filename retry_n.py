import random
from typing import Callable, Any
from functools import wraps


def retry(max_tries: int) -> Callable:
    def retry_n(func: Callable) -> Callable:
        """decorator that retries a function until it returns something other than None"""
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for _ in range(max_tries):
                result = func(*args, **kwargs)
                if result is not None:
                    break
            return result
        return wrapper
    return retry_n


@retry(5)
def return_three() -> int | None:
    """returns the number 3 randomly, otherwise None"""
    number = random.randint(1, 5)
    if number == 3:
        return number
    return None


if __name__ == "__main__":
    print(return_three())
