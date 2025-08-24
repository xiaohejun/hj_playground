from uuid import uuid4
from sim_app.infrastructure.docker.pool import DockerConatainerPoolMgr
from sim_app.sim_engine.example_sim_engine import ExampleSimTask
from sim_app.sim_engine.example_sim_engine.engine import ExampleSimEngine
from sim_app.sim_engine.example_sim_engine.settings import ExampleSimEngineSettings


def test_basic():
    settings = ExampleSimEngineSettings()
    engine = ExampleSimEngine(settings=settings, pool_mgr=DockerConatainerPoolMgr())
    assert engine.settings == settings
    sim_task = ExampleSimTask(
        id=uuid4(),
    )
    engine.runner.run(sim_task)
