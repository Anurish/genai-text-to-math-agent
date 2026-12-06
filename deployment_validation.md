# Deployment Validation

## Scope

This record separates executed local/offline checks from platform tests that require live deployments.

## Test plan

| Test | Question | Expected result | Streamlit live | Hugging Face live |
|---|---|---|---|---|
| Arithmetic | A shopkeeper sells 12 pens at ₹25 each. What is the total revenue? | ₹300 | Passed: ₹300 | Not applicable |
| Percentage | What is 15% of 2,400? | 360 | Passed: 360 | Not applicable |
| Algebra | Solve 3x + 5 = 20. | x = 5 | Passed: x = 5 | Not applicable |
| Initial follow-up | Calculate 20% of 500. | 100 | Passed: ₹100 | Not applicable |
| Follow-up | Now double that result. | 200 | Passed: ₹200; prior result retained in conversation | Not applicable |
| Invalid input | Solve a division by zero. | Graceful error or explanation | Passed: explained division by zero is undefined | Not applicable |

## Executed local validation

- Offline unit tests: 8 tests passed (7 calculator tests and 1 agent configuration test).
- Local Streamlit HTTP endpoint: returned HTTP 200 at `http://127.0.0.1:8501/`.
- Groq-configured local Streamlit endpoint: returned HTTP 200 at `http://127.0.0.1:8502/`.
- Local Streamlit interface: title and chat input rendered successfully.
- Docker image: built successfully as `text-to-math-agent:local`.
- Dockerized Streamlit endpoint: returned HTTP 200 at `http://127.0.0.1:7860/`.
- Groq-configured local Streamlit endpoint returned HTTP 200.
- Missing Groq credential produces an actionable UI message.

## Security validation

- No valid API credential was found in source or deployment configuration.
- `.env` and Streamlit secrets file patterns are excluded by `.gitignore`.
- Docker ignore excludes `.env` and local cache files.
- Actual deployment secret values must never be committed or recorded.

## Actual Streamlit Cloud validation

- Live URL: `https://genai-text-to-math-agent-dxkrz4vn8zgxry8p7sjzvn.streamlit.app/`
- Interface load: Passed. The title and chat input rendered.
- The previous OpenAI integration returned `OpenAIRateLimitError`.
- Groq integration loaded after configuring `GROQ_API_KEY` in Streamlit Cloud Secrets.
- Live responses passed arithmetic, percentage, algebra, context follow-up, and invalid division by zero tests.
- Conversation history was demonstrated when “Now double that result” correctly used the prior ₹100 result and returned ₹200.
- Additional smoke test `2+2` returned `4`.

## Runtime issue observed

On 2026-12-07, the former OpenAI integration returned `OpenAIRateLimitError`. At the user's
request, the app was switched to Groq. A missing-secret error was first confirmed, then the
user added a Groq key through Streamlit Cloud Secrets. The live test set subsequently passed.
