import logging
from collections.abc import Generator

import docker
import pytest

from sim_app.infrastructure.docker.image import ImageSpec
from sim_app.infrastructure.docker.pool import DockerContainerPool

logger = logging.getLogger(__name__)


class FakeContainer:
    def __init__(self, status: str = "running", short_id: str = "abc123") -> None:
        self.status = status
        self.short_id = short_id
        self.removed = False

    def reload(self) -> None:
        # no-op for tests
        return None

    def remove(self, force: bool = False) -> None:
        self.removed = True


@pytest.fixture()
def python_docker_pool() -> Generator[DockerContainerPool]:
    client = docker.from_env()
    image_spec = ImageSpec(image="python:3.11-slim")
    with DockerContainerPool(client=client, image_spec=image_spec) as p:
        p: DockerContainerPool
        yield p
        logger.info(f"label: {p.labels}")
        containers = p.list_containers()

        for container in containers:
            logger.info(f"  - {container.name}")
    # 校验容器都删除了，防止资源泄漏
    assert len(p.list_containers()) == 0


def test_basic_usage(python_docker_pool: DockerContainerPool):
    """
    基础使用场景，执行命令，校验输出
    """
    with python_docker_pool.get_container() as c:
        assert c is not None
        exit_code, output = c.exec_command("python --version")
        assert exit_code == 0
        assert output.startswith("Python 3.11")

        # 流显示输出
        x = 0
        for out, err in c.exec_command_stream(
            "python -c 'import time;\nfor i in range(3):\n    time.sleep(1)\n    print(i)'"
        ):
            assert err is None
            assert out is not None
            assert out == str(x) + "\n"
            logger.info(out)
            x += 1


# def register_image_with_queue(pool: DockerContainerPool, image: str = "alpine:latest") -> Queue:
#     spec = ImageSpec(image=image)
#     pool.register_image(spec)
#     # Access internal queue to seed containers for deterministic tests
#     _, q = pool._container_queue[image]  # type: ignore[attr-defined]
#     return q


# def test_register_image_and_duplicate(pool: DockerContainerPool):
#     spec = ImageSpec(image="alpine:latest")
#     pool.register_image(spec)
#     # Duplicate registration should raise
#     with pytest.raises(ValueError):
#         pool.register_image(spec)


# def test_acquire_returns_existing_running_container(pool: DockerContainerPool):
#     q = register_image_with_queue(pool)
#     c = FakeContainer(status="running", short_id="c1")
#     q.put(c)

#     with pool.acquire("alpine:latest") as got:
#         assert got is c

#     # After context, the same container should be returned to the queue
#     assert not q.empty()
#     back = q.get_nowait()
#     assert back is c


# def test_acquire_recreates_if_not_running(
#     pool: DockerContainerPool, monkeypatch: pytest.MonkeyPatch
# ):
#     q = register_image_with_queue(pool)
#     dead = FakeContainer(status="exited", short_id="dead")
#     q.put(dead)

#     new = FakeContainer(status="running", short_id="newc")
#     monkeypatch.setattr(pool, "_create_container", lambda spec: new)

#     with pool.acquire("alpine:latest") as got:
#         assert got is new
#     # Old one should have been removed
#     assert dead.removed is True
#     # Queue holds the new container
#     back = q.get_nowait()
#     assert back is new


# def test_acquire_creates_when_queue_empty(
#     pool: DockerContainerPool, monkeypatch: pytest.MonkeyPatch
# ):
#     register_image_with_queue(pool)
#     created = FakeContainer(status="running", short_id="created")
#     monkeypatch.setattr(pool, "_create_container", lambda spec: created)

#     with pool.acquire("alpine:latest") as got:
#         assert got is created


# def test_acquire_unregistered_image_raises(pool: DockerContainerPool):
#     with pytest.raises(ValueError):
#         # never registered
#         with pool.acquire("unknown:image"):
#             pass


# def test_acquire_handles_not_found(pool: DockerContainerPool, monkeypatch: pytest.MonkeyPatch):
#     # Seed a container whose reload raises docker.errors.NotFound
#     q = register_image_with_queue(pool)

#     class TestNotFound(Exception):
#         pass

#     import sim_app.infrastructure.docker.pool as mod

#     # Replace only the docker.errors.NotFound reference used in the module
#     mod_docker = types.SimpleNamespace(errors=types.SimpleNamespace(NotFound=TestNotFound))
#     monkeypatch.setattr(mod, "docker", mod_docker)

#     missing = FakeContainer(status="running", short_id="gone")

#     def _raise():
#         raise TestNotFound()

#     missing.reload = _raise  # type: ignore[assignment]
#     q.put(missing)

#     newc = FakeContainer(status="running", short_id="recreated")
#     monkeypatch.setattr(pool, "_create_container", lambda spec: newc)

#     with pool.acquire("alpine:latest") as got:
#         assert got is newc

#     # Ensure the recreated container is returned to the queue
#     back = q.get_nowait()
#     assert back is newc


# def test_basic_usage(pool: DockerContainerPool):
#     image_spec: ImageSpec = ImageSpec(image="python:3.11-slim")
#     pool.register_image(image_spec)
#     with pool.acquire(image_spec.image) as c:
#         assert c is not None
#         exit_code, output = c.exec_command("python --version")
#         assert exit_code == 0
#         assert output.startswith("Python 3.11")

#         # 流显示输出
#         x = 0
#         for out, err in c.exec_command_stream(
#             "python -c 'import time;\nfor i in range(3):\n    time.sleep(1)\n    print(i)'"
#         ):
#             assert err is None
#             assert out is not None
#             assert out == str(x) + "\n"
#             x += 1
