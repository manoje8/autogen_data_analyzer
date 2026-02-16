import warnings
import asyncio

from autogen_agentchat.base import TaskResult
from autogen_agentchat.messages import TextMessage

from team.analyzer_gpt import get_data_analyzer_team
from utils.docker import getDockerCommandlineExecutor, stop_docker, start_docker
from utils.openai_model import get_openai_client


async def main():
    openai_client = get_openai_client()
    docker = getDockerCommandlineExecutor()
    team = get_data_analyzer_team(docker, openai_client)

    try:
        task = 'Can you give me a graph of survived and died in my data data.csv and save it as output.png'

        await start_docker(docker)

        async for message in team.run_stream(task=task):
            print("=*40")

            if isinstance(message, TextMessage):
                print(message.source, ":", message.content)

            elif isinstance(message, TaskResult):
                print("Stop Reason :", ":", message.stop_reason)

    except Exception as e:
        print(f"Error: {e}")
    finally:
        await stop_docker(docker)

if __name__ == "__main__":
    warnings.filterwarnings("ignore")
    asyncio.run(main())