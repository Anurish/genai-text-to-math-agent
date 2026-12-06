# Deployment Validation

## Scope

This record separates executed local/offline checks from platform tests that require live deployments.

## Test plan

| Test | Question | Expected result | Streamlit live | Hugging Face live |
|---|---|---|---|---|
| Arithmetic | A shopkeeper sells 12 pens at ₹25 each. What is the total revenue? | ₹300 | Pending Groq secret and retest | Not applicable |
| Percentage | What is 15% of 2,400? | 360 | Pending Groq secret and retest | Not applicable |
| Algebra | Solve 3x + 5 = 20. | x = 5 | Pending Groq secret and retest | Not applicable |
| Initial follow-up | Calculate 20% of 500. | 100 | Pending Groq secret and retest | Not applicable |
| Follow-up | Now double that result. | 200 | Pending Groq secret and retest | Not applicable |
| Invalid input | Solve a division by zero. | Graceful error or explanation | Pending Groq secret and retest | Not applicable |

## Executed local validation

- Offline unit tests: 8 tests passed (7 calculator tests and 1 agent configuration test).
- Local Streamlit HTTP endpoint: returned HTTP 200 at `http://127.0.0.1:8501/`.
- Groq-configured local Streamlit endpoint: returned HTTP 200 at `http://127.0.0.1:8502/`.
- Local Streamlit interface: title and chat input rendered successfully.
- Docker image: built successfully as `text-to-math-agent:local`.
- Dockerized Streamlit endpoint: returned HTTP 200 at `http://127.0.0.1:7860/`.
- Groq agent responses: not yet tested; the Groq secret must be added to Streamlit Cloud.

## Security validation

- No valid API credential was found in source or deployment configuration.
- `.env` and Streamlit secrets file patterns are excluded by `.gitignore`.
- Docker ignore excludes `.env` and local cache files.
- Actual deployment secret values must never be committed or recorded.

## Actual Streamlit Cloud validation

- Live URL: `https://genai-text-to-math-agent-dxkrz4vn8zgxry8p7sjzvn.streamlit.app/`
- Interface load: Passed. The title and chat input rendered.
- The previous OpenAI integration returned `OpenAIRateLimitError`.
- Groq integration has been committed but is pending `GROQ_API_KEY` configuration and live retesting.

## Runtime issue observed

On 2026-12-07, the Streamlit request using the former OpenAI integration returned
`OpenAIRateLimitError`. The user requested switching to Groq. Live tests must be rerun
after a Groq key with available quota is added as a Streamlit Cloud secret.
