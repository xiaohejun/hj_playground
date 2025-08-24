from uuid import uuid4
from sim_app.infrastructure.docker.pool import DockerConatainerPoolMgr
from sim_app.sim_engine.example_sim_engine import (
    ExampleSimEngine,
    ExampleSimTaskRunner,
    ExampleSimEngineSettings,
    ExampleSimTask,
)


def test_basic():
    with DockerConatainerPoolMgr() as pool_mgr:
        settings = ExampleSimEngineSettings()
        engine = ExampleSimEngine(settings=settings, pool_mgr=pool_mgr)
        sim_task = ExampleSimTask(
            id=uuid4(),
        )
        assert engine.settings == settings
        ExampleSimTaskRunner(engine, sim_task)
