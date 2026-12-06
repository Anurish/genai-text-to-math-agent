---
title: Text-to-Math Agent
emoji: "+"
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
pinned: false
---

# Text-to-Math Agent

## Assignment 39 objective

Deploy the existing Assignment 35 Text-to-Math Agent to Streamlit Community Cloud and Hugging Face Spaces while preserving the LangChain agent, restricted calculator, OpenAI integration, Streamlit interface, and session-state conversation history.

## Features

- Arithmetic word problems
- Percentage calculations
- Linear and quadratic equation solving
- Restricted, safe mathematical expression evaluation
- Follow-up questions using Streamlit session history
- Clear-conversation control
- Graceful missing-key and API-failure handling

## Technology stack

- Python
- LangChain
- OpenAI API
- SymPy
- Streamlit
- Docker

## Project structure

- `app.py`: Streamlit deployment entrypoint
- `task2_math_agent.py`: LangChain math agent
- `calculator.py`: restricted calculator and equation solver
- `task3_app.py`: preserved Assignment 35 Streamlit implementation
- `test_calculator.py`: offline calculator tests
- `requirements.txt`: Python dependencies
- `Dockerfile`: Hugging Face Docker deployment
- `.env.example`: environment variable template
- `platform_comparison.md`: platform analysis
- `deployment_validation.md`: test record

## Local installation

Requires Python 3.10 or newer.

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Set `OPENAI_API_KEY` and optionally `OPENAI_MODEL` in `.env`. Do not commit `.env`.

```powershell
python -m unittest test_calculator.py
python -m streamlit run app.py --server.address=127.0.0.1 --server.port=8501
```

## Streamlit Community Cloud deployment

1. Push the repository to GitHub.
2. Open `https://share.streamlit.io/`.
3. Create a new app from the repository.
4. Set `app.py` as the main file.
5. In Streamlit Cloud Secrets, set:

In Streamlit Cloud Secrets, add `OPENAI_API_KEY` with the value entered only in the platform secret field and set `OPENAI_MODEL` to `gpt-4o-mini`.

Never commit the key or place it in `README.md`.

## Hugging Face Spaces deployment

1. Create a Docker SDK Space named `text-to-math-agent`.
2. Upload this repository or connect it to GitHub.
3. Use the included `Dockerfile`; it listens on `0.0.0.0:7860`.
4. Add `OPENAI_API_KEY` as a Hugging Face Space Secret.
5. Optionally set `OPENAI_MODEL` to `gpt-4o-mini`.
6. Select free CPU hosting if available and inspect build/runtime logs.

## Deployment links

GitHub repository: https://github.com/Anurish/genai-text-to-math-agent

Streamlit Community Cloud: https://genai-text-to-math-agent-dxkrz4vn8zgxry8p7sjzvn.streamlit.app/

Hugging Face Space: Not yet deployed.

Actual URLs will be added only after deployment and live testing.

## Testing and validation

Executed local validation:
- 7 offline unit tests passed.
- Local Streamlit endpoint returned HTTP 200.
- Local interface title and chat input rendered.

Live test results are maintained in `deployment_validation.md`.

## Known limitations

- An OpenAI API key is required for live agent responses.
- OpenAI usage may incur charges.
- Hugging Face free CPU resources may sleep or restart.
- Streamlit Community Cloud free resources may be limited or temporarily unavailable.
