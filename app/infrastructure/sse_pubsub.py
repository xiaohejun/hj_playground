import redis
from .redis_client import RedisClient, AsyncRedisClient
from sse_starlette import EventSourceResponse, JSONServerSentEvent


class SSEPub:
    def __init__(self, client: RedisClient) -> None:
        self._redis_client: redis.Redis = client.client

    def publish(self, channel: str, message: str):
        self._redis_client.set(channel, message)
        self._redis_client.publish(channel, message)


class AsyncSSESub:
    def __init__(self, client: AsyncRedisClient) -> None:
        self._redis_client: redis.asyncio.Redis = client.client

    async def subscribe(self, channel: str) -> EventSourceResponse:
        async def _subscribe():
            prev_data = await self._redis_client.get(channel)
            if prev_data:
                yield prev_data
            async with self._redis_client.pubsub() as pubsub:
                await pubsub.subscribe(channel)
                async for message in pubsub.listen():
                    print(message)
                    if message["type"] == "message":
                        print(message["data"])
                        yield message["data"]

        return EventSourceResponse(_subscribe())
