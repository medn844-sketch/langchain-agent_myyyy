from fastapi import FastAPI
from langserve import add_routes
from agent import agent

app = FastAPI(title="LangChain Agent API")

add_routes(app, agent, path="/invoke")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
