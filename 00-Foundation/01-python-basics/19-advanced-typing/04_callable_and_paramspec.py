"""
Topic: Callable and ParamSpec
-----------------------------
Functions are objects, so they can be passed around: callbacks, hooks, strategies.
Callable describes a function's shape:

    Callable[[int, str], bool]     # takes (int, str), returns bool
    Callable[[], None]             # takes nothing, returns nothing
    Callable[..., T]               # any arguments, returns T

ParamSpec: "the SAME parameters as another function", used to type decorators so the
wrapped function keeps its real signature (editor autocompletion still works).

    P = ParamSpec("P"); R = TypeVar("R")
    def deco(func: Callable[P, R]) -> Callable[P, R]: ...
"""

import functools
import time
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


# 1. A function that receives another function
def apply_twice(func: Callable[[int], int], value: int) -> int:
    return func(func(value))


print(apply_twice(lambda x: x * 3, 2))  # 18
# apply_twice(str.upper, 2)   -> mypy: Argument 1 to "apply_twice" has incompatible type "Callable[[str], str]"; expected "Callable[[int], int]"


# 2. Callbacks: e.g. progress reporting during training
ProgressCallback = Callable[[int, float], None]     # (epoch, loss) -> None


def train(epochs: int, on_epoch_end: ProgressCallback) -> None:
    loss = 1.0
    for epoch in range(1, epochs + 1):
        loss *= 0.5
        on_epoch_end(epoch, loss)


def print_progress(epoch: int, loss: float) -> None:
    print(f"  epoch {epoch}: loss={loss:.3f}")


train(3, print_progress)
#   epoch 1: loss=0.500
#   epoch 2: loss=0.250
#   epoch 3: loss=0.125

history: list[float] = []
train(2, lambda epoch, loss: history.append(loss))
print(history)                          # [0.5, 0.25]


# 3. Returning a function (factory)
def make_multiplier(n: int) -> Callable[[float], float]:
    def multiply(x: float) -> float:
        return x * n
    return multiply


double = make_multiplier(2)
print(double(3.5))                      # 7.0


# 4. A dict of strategies
Operation = Callable[[float, float], float]
OPS: dict[str, Operation] = {
    "add": lambda a, b: a + b,
    "mul": lambda a, b: a * b,
}
print(OPS["mul"](4, 5))                 # 20


# 5. Typing a decorator with ParamSpec: the wrapped function keeps its signature
def timed(func: Callable[P, R]) -> Callable[P, R]:
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"  {func.__name__} took {time.perf_counter() - start:.3f}s")
        return result
    return wrapper


@timed
def summarize(text: str, max_words: int = 3) -> str:
    time.sleep(0.05)
    return " ".join(text.split()[:max_words])


print(summarize("Python makes AI engineering easier", max_words=2))
#   summarize took 0.050s   (e.g.)
# Python makes
# summarize(123)   -> mypy: Argument 1 to "summarize" has incompatible type "int"; expected "str"
#                   (without ParamSpec the decorator would hide this error)


# 6. A retry decorator with arguments, still fully typed
def retry(times: int) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError as e:
                    print(f"  attempt {attempt} failed: {e}")
            raise RuntimeError("all retries failed")
        return wrapper
    return decorator


calls = {"n": 0}


@retry(times=3)
def call_api(prompt: str) -> str:
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("timeout")
    return f"answer to {prompt!r}"


print(call_api("hi"))
#   attempt 1 failed: timeout
#   attempt 2 failed: timeout
# answer to 'hi'
