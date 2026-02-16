import asyncio
import os.path

import streamlit as st
from autogen_agentchat.base import TaskResult
from autogen_agentchat.messages import TextMessage

from team.analyzer_gpt import get_data_analyzer_team
from utils.docker import getDockerCommandlineExecutor, stop_docker, start_docker
from utils.openai_model import get_openai_client

st.title("AutoGen Data Analyzer")

uploaded_file = st.file_uploader("Choose a file", type="csv")

if 'messages' not in st.session_state:
    st.session_state['messages'] = []

if "autogen_team_state" not in st.session_state:
    st.session_state['autogen_team_state'] = None


task = st.chat_input("Enter your task")

async def run_analyzer(task):
    openai_client = get_openai_client()
    docker = getDockerCommandlineExecutor()

    try:
        await start_docker(docker)

        team = get_data_analyzer_team(docker, openai_client)

        if st.session_state.autogen_team_state is not None:
            await team.load_state(st.session_state.autogen_team_state)


        async for message in team.run_stream(task=task):
            if isinstance(message, TextMessage):
                print(msg := f"{message.source}: {message.content}")

                if msg.startswith('user'):
                    with st.chat_message('user'):
                        st.markdown(msg)
                elif msg.startswith('Data_Analyzer_Agent'):
                    with st.chat_message('Data_Analyzer_Agent'):
                        st.markdown(msg)
                elif msg.startswith('CodeExecutor'):
                    with st.chat_message('Code Runner'):
                        st.markdown(msg)

                st.session_state.messages.append(msg)

            elif isinstance(message, TaskResult):
                print(msg := f"Stop reason: {message.stop_reason}")

                st.markdown(msg)
                st.session_state.messages.append(msg)

        st.session_state.autogen_team_state = await team.save_state()

        return None

    except Exception as e:
        st.error(f"Error: {str(e)}")
        return e
    finally:
        await stop_docker(docker)


if st.session_state.messages:
    for msg in st.session_state.messages:
        st.markdown(msg)


if task:
    if uploaded_file is not None and task:
        if not os.path.exists('temp'):
            os.makedirs('temp', exist_ok=True)

        with open('temp/data.csv', 'wb') as f:
            f.write(uploaded_file.getbuffer())

    error = asyncio.run(run_analyzer(task))

    if error:
        st.error(f"An error occurred: {error}")

    if os.path.exists("temp/output.png"):
        st.image("temp/output.png", caption="Analysis file")


else:
    st.warning("No task to run")
