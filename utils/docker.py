from autogen_ext.code_executors import DockerCommandLineCodeExecutor

from utils.constants import WORK_DIR_DOCKER, TIMEOUT_DOCKER


def getDockerCommandlineExecutor():
    docker = DockerCommandLineCodeExecutor(
        work_dir=WORK_DIR_DOCKER,
        timeout=TIMEOUT_DOCKER
    )

    return docker

async def start_docker(docker):
    print("docker starting")
    await docker.start()
    print("docker started")


async def stop_docker(docker):
    print("docker stopping")
    await docker.stop()
    print("docker stopped")