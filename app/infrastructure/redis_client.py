import redis
from dataclasses import dataclass, asdict
from contextlib import AbstractContextManager, AbstractAsyncContextManager


@dataclass(frozen=True)
class RedisClientSettings:
    url: str


class RedisClient(
    AbstractContextManager,
):
    def __init__(self, settings: RedisClientSettings):
        self._client = redis.Redis.from_url(
            **asdict(settings), encoding="utf-8", decode_responses=True
        )

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._client.close()

    @property
    def client(self) -> redis.Redis:
        return self._client


class AsyncRedisClient(AbstractAsyncContextManager):
    def __init__(
        self,
        settings: RedisClientSettings,
    ):
        self._client = redis.asyncio.Redis.from_url(
            **asdict(settings), encoding="utf-8", decode_responses=True
        )

    async def __aexit__(self, exc_type, exc_value, traceback):
        await self._client.aclose()

    @property
    def client(self) -> redis.asyncio.Redis:
        return self._client


import asyncio
import threading
import time


async def async_main():
    async with AsyncRedisClient(RedisClientSettings(url="redis://localhost:6379")) as client:
        await client.client.set("key", "value")
        print(await client.client.get("key"))
        async with client.client.pubsub() as pubsub:
            await pubsub.subscribe("channel")
            async for message in pubsub.listen():
                print(message)
                if message["type"] == "message":
                    print(message["data"])


def main():
    with RedisClient(RedisClientSettings(url="redis://localhost:6379")) as client:
        client.client.set("key", "value")
        print(client.client.get("key"))
        for i in range(10):
            client.client.publish("channel", f"hello {i}")
            time.sleep(1)


if __name__ == "__main__":
    threading.Thread(target=main).start()
    asyncio.run(async_main())
