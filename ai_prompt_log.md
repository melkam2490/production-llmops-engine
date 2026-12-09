

\# AI Prompt Log



\## Original AI Prompt

Help me build a production LLMOps application with semantic caching, Redis, FastAPI, automated tests, and a Streamlit dashboard. Explain the code step by step.



\## Bug 1: Paraphrase Cache Miss

\*\*Problem:\*\* Similar questions did not always return a cached answer.



\*\*Cause:\*\* The cosine similarity threshold was set to 0.95, which was too strict for some paraphrased questions.



\*\*Fix:\*\* Test similar questions and evaluate the similarity threshold before changing it.



\## Bug 2: Force Refresh

\*\*Problem:\*\* The API could return an old cached answer when a fresh response was requested.



\*\*Fix:\*\* Added a `force\_refresh` option so the API skips the cache and creates a new response.



\## Testing

Five tests passed:

\- Exact cache match

\- Dissimilar question

\- Similar question

\- Force refresh

\- Health endpoint



\## Reflection

AI helped me understand semantic caching, testing, and debugging. I reviewed the generated code and tested the application.



