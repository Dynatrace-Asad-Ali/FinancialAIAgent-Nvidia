from langchain_openai import ChatOpenAI
from langgraph_supervisor import create_supervisor
from langchain.agents import create_agent
from config.settings import APIConfig 


def supervisor_agent(apiConfig:APIConfig,news_agent: create_agent, fundamental_agent:create_agent, technical_agent:create_agent) -> create_supervisor:

    model = ChatOpenAI(
       base_url="https://[IP_ADDRESS]/",
        api_key="dummy-key",
        model="meta/llama-3.3-70b-instruct",
      )

    supervisor = create_supervisor(
      model=model,
      agents=[news_agent, fundamental_agent,technical_agent],
      prompt=(
          "You are a supervisor managing three agents:\n"
          "- a news agent. Assign news-related tasks to this agent. Use this agent for real news and Do not use this agent for funny or humorous news\n"
          "- a fundamental agent. Assign fundamental analysis tasks to this agent.Do not use this agent for funny or humorous news\n"
          "- a technical agent. Assign technical analysis tasks to this agent. Do not use this agent for funny or humorous news\n"
          "- For stock analysis use news agent, fundamental agent and technical agent\n"
          "- Do not answer questions about anything else.\n"
          "- Please show all the reasoning and planning that you are doing as part of the agent and tool selection"
          # "Assign work to one agent at a time, do not call agents in parallel.\n"
          "Do not do any work yourself."
          "After you get the results, send the results to the users"
        ),
        add_handoff_back_messages=True,
        output_mode="full_history",
    )
    return supervisor
