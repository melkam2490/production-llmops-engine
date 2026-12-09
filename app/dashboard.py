
import streamlit as st
import requests
import time

st.set_page_config(
    page_title="LLMOps Dashboard",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Production LLMOps Dashboard")
st.write("Monitor your semantic cache and API performance.")

API_URL = "http://127.0.0.1:8000"

# Check API health
try:
    health = requests.get(f"{API_URL}/health", timeout=5)
    if health.status_code == 200:
        st.success("API is healthy")
    else:
        st.error("API is not healthy")
except requests.exceptions.RequestException:
    st.error("Cannot connect to API. Start FastAPI first.")

st.divider()

st.subheader("Test Semantic Cache")

question = st.text_input("Enter your question:")

if st.button("Send Question"):
    if question.strip():
        try:
            start = time.perf_counter()

            response = requests.post(
                f"{API_URL}/api/chat",
                json={"message": question},
                timeout=60
            )

            latency = (time.perf_counter() - start) * 1000

            if response.status_code == 200:
                data = response.json()

                st.subheader("Response")
                st.write(data["response"])

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Cache Status",
                        "HIT" if data["cache_hit"] else "MISS"
                    )

                with col2:
                    st.metric("Response Latency", f"{latency:.2f} ms")
            else:
                st.error(f"API error: {response.status_code}")

        except requests.exceptions.RequestException as error:
            st.error(f"Request failed: {error}")
    else:
        st.warning("Please enter a question.")
