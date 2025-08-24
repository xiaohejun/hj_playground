"""封装docker-py的容器"""

from __future__ import annotations

from collections.abc import Generator

from docker.models.containers import Container

from sim_app.design_pattern.delegator import delegate_to


@delegate_to(Container, "_container")
class DockerContainer:
    """
    封装原始的Docker容器类，提供更友好的接口
    """

    def __init__(self, container: Container):
        """容器类
        Args:
            container (Container): 原始的docker容器实例
        """
        self._container = container

    def exec_command(self, command: str | list[str]) -> tuple[int, str]:
        """
        执行命令,返回退出码和输出
        """
        exec_result = self._container.exec_run(command)
        return exec_result.exit_code, exec_result.output.decode("utf-8")

    def exec_command_stream(self, command: str | list[str]) -> Generator[tuple[str, str]]:
        """
        执行命令,返回stdout, stderr的输出流
        """
        env = None
        if "python" in command:
            # python命令需要设置环境变量PYTHONUNBUFFERED清除缓冲区才能获取流式输出
            env = {"PYTHONUNBUFFERED": "1"}
        exec_result = self._container.exec_run(
            command,
            stream=True,
            demux=True,
            environment=env,
        )
        for out, err in exec_result.output:
            out_str, err_str = None, None
            if out:
                out_str: str = out.decode("utf-8")
            if err:
                err_str: str = err.decode("utf-8")
            yield out_str, err_str
