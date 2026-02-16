import traceback
import warnings
import asyncio

from autogen_agentchat.agents import CodeExecutorAgent
from pathlib import Path

from autogen_agentchat.messages import TextMessage
from autogen_core import CancellationToken
from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor


def get_code_executor_agent(code_executor):
    code_executor_agent = CodeExecutorAgent(
        name="CodeExecutor",
        code_executor=code_executor,
        supported_languages=["python", "sh", "bash"],
    )

    return code_executor_agent


async def main():
    work_dir = Path("workdir")
    work_dir.mkdir(exist_ok=True)

    docker = DockerCommandLineCodeExecutor(
        work_dir=work_dir,
        timeout=120,
    )

    code_executor_agent = get_code_executor_agent(docker)

    task = TextMessage(
        content="""
        Here is the python code which you have to run:
```python
print("Hello World")
```
        """,
        source="User"
    )

    try:
        await docker.start()

        res = await code_executor_agent.on_messages(
            messages=[task],
            cancellation_token=CancellationToken()
        )

        print(f"Result is: {res.chat_message.content}")

        if res.inner_messages:
            print(f"Inner messages: {res.inner_messages}")

    except Exception as e:
        print(f"Error: {e}")
        print("\n Full traceback:")
        traceback.print_exc()
        raise e

    finally:
        try:
            await docker.stop()
            print("Docker stopped")
        except Exception as e:
            print(f"Error stopping docker: {e}")


if __name__ == "__main__":
    warnings.filterwarnings("ignore")
    asyncio.run(main())