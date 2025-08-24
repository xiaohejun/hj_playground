"""
Thread-safe dictionary for Python with fine-grained read/write locking.

Features
--------
- Implements collections.abc.MutableMapping so it behaves like a normal dict
- Reader/Writer lock allows concurrent reads and exclusive writes
- Atomic helpers: put_if_absent, compute, compute_if_absent, compute_if_present
- Snapshotting keys/items/values to avoid runtime errors from concurrent mods
- Context managers for explicit read/write critical sections

Usage
-----
from thread_safe_dict import ThreadSafeDict

m = ThreadSafeDict[str, int]()
m["a"] = 1
print(m.get("a"))

# Atomic compute
m.compute("a", lambda old: (old or 0) + 10)

# Concurrent usage example (see __main__)

Notes
-----
- This is an in-process synchronization only; it does not coordinate across processes.
- All public methods are safe to call from multiple threads.
- The RWLock implementation favors writers to avoid writer starvation.
"""

from __future__ import annotations

import threading
from collections.abc import Callable, Iterable, Iterator, MutableMapping
from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class RWLock:
    """A simple reader-writer lock with writer preference.

    - Multiple readers may hold the lock simultaneously.
    - Writers acquire exclusivity.
    - Writers are preferred over readers once a writer is waiting (to avoid starvation).
    """

    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._ok_to_read = threading.Condition(self._lock)
        self._ok_to_write = threading.Condition(self._lock)
        self._active_readers = 0
        self._active_writers = 0
        self._waiting_writers = 0

    # Read side
    def acquire_read(self) -> None:
        with self._lock:
            while self._active_writers > 0 or self._waiting_writers > 0:
                self._ok_to_read.wait()
            self._active_readers += 1

    def release_read(self) -> None:
        with self._lock:
            self._active_readers -= 1
            if self._active_readers == 0:
                self._ok_to_write.notify()

    # Write side
    def acquire_write(self) -> None:
        with self._lock:
            self._waiting_writers += 1
            try:
                while self._active_writers > 0 or self._active_readers > 0:
                    self._ok_to_write.wait()
                self._active_writers = 1
            finally:
                self._waiting_writers -= 1

    def release_write(self) -> None:
        with self._lock:
            self._active_writers = 0
            # Prefer writers first
            if self._waiting_writers > 0:
                self._ok_to_write.notify()
            else:
                self._ok_to_read.notify_all()

    # Context helpers
    def read_lock(self):
        class _CM:
            def __enter__(_self):
                self.acquire_read()

            def __exit__(_self, exc_type, exc, tb):
                self.release_read()

        return _CM()

    def write_lock(self):
        class _CM:
            def __enter__(_self):
                self.acquire_write()

            def __exit__(_self, exc_type, exc, tb):
                self.release_write()

        return _CM()


class ThreadSafeDict(MutableMapping[K, V], Generic[K, V]):
    def __init__(self, init: Iterable[tuple[K, V]] | dict[K, V] | None = None) -> None:
        self._data: dict[K, V] = {}
        self._lock = RWLock()
        if init is not None:
            if isinstance(init, dict):
                with self._lock.write_lock():
                    self._data.update(init)
            else:
                with self._lock.write_lock():
                    for k, v in init:
                        self._data[k] = v

    # --- Required by MutableMapping ---
    def __getitem__(self, key: K) -> V:
        with self._lock.read_lock():
            return self._data[key]

    def __setitem__(self, key: K, value: V) -> None:
        with self._lock.write_lock():
            self._data[key] = value

    def __delitem__(self, key: K) -> None:
        with self._lock.write_lock():
            del self._data[key]

    def __iter__(self) -> Iterator[K]:
        # iterate over a snapshot to avoid race with writers
        with self._lock.read_lock():
            return iter(list(self._data.keys()))

    def __len__(self) -> int:
        with self._lock.read_lock():
            return len(self._data)

    # --- Standard dict-like helpers (thread-safe) ---
    def get(self, key: K, default: V | None = None) -> V | None:  # type: ignore[override]
        with self._lock.read_lock():
            return self._data.get(key, default)  # type: ignore[return-value]

    def pop(self, key: K, default: object = ...):  # type: ignore[override]
        with self._lock.write_lock():
            if default is ...:
                return self._data.pop(key)
            return self._data.pop(key, default)

    def popitem(self) -> tuple[K, V]:
        with self._lock.write_lock():
            return self._data.popitem()

    def clear(self) -> None:
        with self._lock.write_lock():
            self._data.clear()

    def update(self, other: Iterable[tuple[K, V]] | dict[K, V] | None = None, **kwargs: V) -> None:  # type: ignore[override]
        with self._lock.write_lock():
            if other is not None:
                if isinstance(other, dict):
                    self._data.update(other)
                else:
                    for k, v in other:
                        self._data[k] = v
            if kwargs:
                for k, v in kwargs.items():
                    self._data[k] = v

    def setdefault(self, key: K, default: V | None = None) -> V | None:  # type: ignore[override]
        with self._lock.write_lock():
            return self._data.setdefault(key, default)  # type: ignore[return-value]

    def __contains__(self, key: object) -> bool:  # type: ignore[override]
        with self._lock.read_lock():
            return key in self._data

    def keys(self) -> list[K]:  # snapshot
        with self._lock.read_lock():
            return list(self._data.keys())

    def values(self) -> list[V]:  # snapshot
        with self._lock.read_lock():
            return list(self._data.values())

    def items(self) -> list[tuple[K, V]]:  # snapshot
        with self._lock.read_lock():
            return list(self._data.items())

    def snapshot(self) -> dict[K, V]:
        with self._lock.read_lock():
            return dict(self._data)

    # --- Atomic utilities ---
    def put_if_absent(self, key: K, value: V) -> tuple[bool, V]:
        """If key is absent, set it to value and return (True, value).
        If present, return (False, existing_value) without overwriting.
        """
        with self._lock.write_lock():
            if key in self._data:
                return False, self._data[key]
            self._data[key] = value
            return True, value

    def compute(self, key: K, fn: Callable[[V | None], V | None]) -> V | None:
        """Atomically set key -> fn(old_value_or_None). If fn returns None, delete key.
        Returns the new value (or None if deleted).
        """
        with self._lock.write_lock():
            old = self._data.get(key)
            new = fn(old)
            if new is None:
                if key in self._data:
                    del self._data[key]
                return None
            self._data[key] = new
            return new

    def compute_if_absent(self, key: K, factory: Callable[[], V]) -> V:
        with self._lock.write_lock():
            if key in self._data:
                return self._data[key]
            v = factory()
            self._data[key] = v
            return v

    def compute_if_present(self, key: K, fn: Callable[[V], V | None]) -> V | None:
        with self._lock.write_lock():
            if key not in self._data:
                return None
            new = fn(self._data[key])
            if new is None:
                del self._data[key]
                return None
            self._data[key] = new
            return new

    # --- Explicit locking (advanced) ---
    def read_lock(self):
        return self._lock.read_lock()

    def write_lock(self):
        return self._lock.write_lock()

    def __repr__(self) -> str:  # thread-safe repr
        with self._lock.read_lock():
            return f"ThreadSafeDict({self._data!r})"


if __name__ == "__main__":
    cnt = 0

    def func():
        global cnt
        for i in range(100000):
            cnt += 1

    threads = []
    for i in range(100):
        thread = threading.Thread(target=func)
        threads.append(thread)
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(cnt)
    # import time
    # import random
    # import threading

    # d = ThreadSafeDict[str, int]({"a": 1})

    # def reader(tid: int):
    #     for _ in range(1000):
    #         _ = d.get("a")
    #         _ = "b" in d
    #         _ = len(d)
    #         time.sleep(0.0005)
    #     print(f"reader {tid} done")

    # def writer(tid: int):
    #     for i in range(500):
    #         d.compute("a", lambda old: (old or 0) + 1)
    #         if i % 50 == 0:
    #             d.setdefault("b", 0)
    #         if i % 120 == 0:
    #             d.update({"c": random.randint(0, 10)})
    #         time.sleep(0.0008)
    #     print(f"writer {tid} done")

    # threads = [
    #     threading.Thread(target=reader, args=(1,)),
    #     threading.Thread(target=reader, args=(2,)),
    #     threading.Thread(target=writer, args=(1,)),
    #     threading.Thread(target=writer, args=(2,)),
    # ]
    # for t in threads:
    #     t.start()
    # for t in threads:
    #     t.join()

    # print("final:", d.snapshot())
