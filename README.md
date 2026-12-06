# Text-to-Math Agent

## Assignment 39 objective

Deploy the existing Assignment 35 Text-to-Math Agent to Streamlit Community Cloud while preserving the LangChain agent, restricted calculator, Streamlit interface, and session-state conversation history. The model provider has been changed from OpenAI to Groq at the user's request.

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
- Groq API through LangChain's `ChatGroq`
- SymPy
- Streamlit
- Docker

## Project structure

- `app.py`: Streamlit deployment entrypoint
- `task2_math_agent.py`: LangChain math agent
- `calculator.py`: restricted calculator and equation solver
- `task3_app.py`: preserved Assignment 35 Streamlit implementation
- `test_calculator.py`: offline calculator tests
- `test_agent_configuration.py`: missing Groq credential check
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

Set `GROQ_API_KEY` and optionally `GROQ_MODEL` in `.env`. Do not commit `.env`.

```powershell
python -m unittest test_calculator.py
python -m streamlit run app.py --server.address=127.0.0.1 --server.port=8501
```

## Streamlit Community Cloud deployment

1. Push the repository to GitHub.
2. Open `https://share.streamlit.io/`.
3. Create a new app from the repository.
4. Set `app.py` as the main file.
5. In Streamlit Cloud Secrets, add `GROQ_API_KEY` with the key value entered only in the platform secret field. Optionally set `GROQ_MODEL` to `openai/gpt-oss-20b`.

Never commit the key or place it in `README.md`.

## Deployment links

GitHub repository: https://github.com/Anurish/genai-text-to-math-agent

Streamlit Community Cloud: https://genai-text-to-math-agent-dxkrz4vn8zgxry8p7sjzvn.streamlit.app/

Hugging Face Space: Not deployed; current Space creation requires a paid plan for Docker compute.

Actual URLs will be added only after deployment and live testing.

## Testing and validation

Executed local validation:
- 8 offline unit tests passed.
- Local Streamlit endpoint returned HTTP 200.
- Local interface title and chat input rendered.
- Live Streamlit/Groq tests passed arithmetic, percentage, algebra, follow-up history, and invalid division-by-zero handling. See `deployment_validation.md`.

Live test results are maintained in `deployment_validation.md`.

## Known limitations

- A Groq API key with available quota is required for live agent responses.
- Groq rate limits and model availability depend on the account and selected model.
- Streamlit Community Cloud free resources may be limited or temporarily unavailable.
