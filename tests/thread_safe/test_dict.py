import threading

from sim_app.thread_safe.dict import ThreadSafeDict


def test_set_and_get():
    m = ThreadSafeDict[str, int]()
    m["a"] = 1
    assert m["a"] == 1
    assert m.get("b") is None


def test_put_if_absent_and_compute():
    m = ThreadSafeDict[str, int]()
    created, val = m.put_if_absent("x", 10)
    assert created is True and val == 10

    created, val = m.put_if_absent("x", 20)
    assert created is False and val == 10

    # increment atomically
    new = m.compute("x", lambda old: (old or 0) + 5)
    assert new == 15 and m["x"] == 15


def test_concurrent_compute_increments():
    m = ThreadSafeDict[str, int]({"n": 0})

    def inc_many(times: int):
        for _ in range(times):
            m.compute("n", lambda old: (old or 0) + 1)

    threads = [threading.Thread(target=inc_many, args=(100,)) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    # 10 threads * 100 increments each
    assert m["n"] == 1000
