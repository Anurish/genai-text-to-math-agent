# Deployment Validation

## Scope

This record separates executed local/offline checks from platform tests that require live deployments.

## Test plan

| Test | Question | Expected result | Streamlit live | Hugging Face live |
|---|---|---|---|---|
| Arithmetic | A shopkeeper sells 12 pens at ₹25 each. What is the total revenue? | ₹300 | Failed: OpenAI quota/rate limit | Not yet executed |
| Percentage | What is 15% of 2,400? | 360 | Not yet executed | Not yet executed |
| Algebra | Solve 3x + 5 = 20. | x = 5 | Not yet executed | Not yet executed |
| Initial follow-up | Calculate 20% of 500. | 100 | Not yet executed | Not yet executed |
| Follow-up | Now double that result. | 200 | Not yet executed | Not yet executed |
| Invalid input | Solve a division by zero. | Graceful error or explanation | Not yet executed | Not yet executed |

## Executed local validation

- Offline unit tests: 7 tests passed.
- Local Streamlit HTTP endpoint: returned HTTP 200 at `http://127.0.0.1:8501/`.
- Local Streamlit interface: title and chat input rendered successfully.
- Docker image: built successfully as `text-to-math-agent:local`.
- Dockerized Streamlit endpoint: returned HTTP 200 at `http://127.0.0.1:7860/`.
- Missing/placeholder credentials: a live OpenAI call was not executed.

## Security validation

- No valid API credential was found in source or deployment configuration.
- `.env` and Streamlit secrets file patterns are excluded by `.gitignore`.
- Docker ignore excludes `.env` and local cache files.
- Actual deployment secret values must never be committed or recorded.

## Live deployment status

No live URLs or live test outcomes are recorded until the Streamlit and Hugging Face deployments are reachable and successfully tested.

## Actual Streamlit Cloud validation

- Live URL: `https://genai-text-to-math-agent-dxkrz4vn8zgxry8p7sjzvn.streamlit.app/`
- Interface load: Passed. The title and chat input rendered.
- Arithmetic chat request: Executed live. The request reached OpenAI but was blocked by `OpenAIRateLimitError`.
- Result: Arithmetic output was not passed because the provider returned quota/rate-limit failure.
- Other live scenarios: Not executed successfully until a key with available quota is configured.

## Runtime issue observed

On 2026-12-07, a Streamlit request returned `OpenAIRateLimitError`. This confirms the
provider request was attempted, but the OpenAI account or key had no usable quota/rate-limit
capacity. The UI now displays a targeted quota/rate-limit message instead of exposing a raw
provider exception.
