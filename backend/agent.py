import os
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, load_tools

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    openai_api_key=os.environ["OPENAI_API_KEY"],
)

tools = load_tools(
    ["serpapi", "llm-math"],
    llm=llm,
    serpapi_api_key=os.environ["SERPAPI_API_KEY"],
)

agent = initialize_agent(
    tools,
    llm,
    agent="zero-shot-react-description",
    verbose=True,
)
