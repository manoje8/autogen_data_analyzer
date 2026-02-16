from autogen_agentchat.agents import AssistantAgent
from agents.prompts.DataAnalyzerAgentPrompt import DATA_ANALYZER_MSG

def get_data_analyzer_agent(model_client):
    data_analyzer_agent = AssistantAgent(
        name="data_analyzer_agent",
        description="Data Analyzer Agent helps to solve data analysis tasks and give code as well",
        model_client=model_client,
        system_message=DATA_ANALYZER_MSG,
    )

    return data_analyzer_agent