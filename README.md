

A LangChain agent served via LangServe with a Gradio frontend.


langchain-agent/
├── backend/
│   ├── agent.py        
│   ├── server.py      3 port 8000
│   └── requirements.txt
├── frontend/
│   ├── app.py            # Gradio UI (port 7860)
│   └── requirements.txt
├── .vscode/
│   ├── launch.json       # Debug configs including "Run All"
│   ├── settings.json
│   └── extensions.json
├── .env.example
├── .gitignore
├── Dockerfile
└── docker-compose.yml
```

## Setup

## Copy the env file and fill in your keys


