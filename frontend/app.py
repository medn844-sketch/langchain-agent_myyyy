import os
import requests
import gradio as gr

API_URL = os.environ.get("API_URL", "http://localhost:8000/invoke")


def chat_with_agent(message: str, history: list) -> str:
    try:
        response = requests.post(API_URL, json={"input": message}, timeout=30)
        response.raise_for_status()
        return response.json().get("output", "No output returned.")
    except requests.exceptions.ConnectionError:
        return "Error: cannot reach the backend. Make sure server.py is running."
    except Exception as e:
        return f"Error: {e}"


demo = gr.ChatInterface(
    fn=chat_with_agent,
    title="LangChain Agent",
    description="Ask anything. The agent uses web search and math tools.",
    examples=[
        "What is the current price of Bitcoin?",
        "What is 25 multiplied by 48?",
        "Who won the last FIFA World Cup?",
    ],
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
