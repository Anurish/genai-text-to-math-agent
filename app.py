import os
import streamlit as st
from groq import APIConnectionError, AuthenticationError, RateLimitError
from task2_math_agent import build_agent, solve

try:
    groq_key = st.secrets.get('GROQ_API_KEY')
except st.errors.StreamlitSecretNotFoundError:
    groq_key = None
if groq_key:
    os.environ['GROQ_API_KEY'] = groq_key

try:
    groq_model = st.secrets.get('GROQ_MODEL')
except st.errors.StreamlitSecretNotFoundError:
    groq_model = None
if groq_model:
    os.environ['GROQ_MODEL'] = groq_model

st.title('Text-to-Math Agent')
st.caption('Arithmetic, percentages and simple algebra')
if 'history' not in st.session_state:
    st.session_state.history = []
if st.sidebar.button('Clear conversation'):
    st.session_state.history = []
    st.rerun()
for message in st.session_state.history:
    with st.chat_message(message['role']):
        st.markdown(message['content'])
if question := st.chat_input('Enter your math problem'):
    with st.chat_message('user'):
        st.markdown(question)
    try:
        with st.chat_message('assistant'):
            with st.spinner('Calculating...'):
                answer = solve(build_agent(), question, st.session_state.history)
            st.markdown(answer)
        st.session_state.history.extend([{'role': 'user', 'content': question},
                                         {'role': 'assistant', 'content': answer}])
    except Exception as exc:
        if isinstance(exc, RateLimitError):
            st.error(
                'Groq quota or rate limit reached. Check your Groq plan or wait for '
                'the rate limit to reset, then try again.'
            )
        elif isinstance(exc, AuthenticationError):
            st.error('Groq authentication failed. Verify the GROQ_API_KEY secret.')
        elif isinstance(exc, APIConnectionError):
            st.error('Unable to reach Groq. Check your connection and try again.')
        elif isinstance(exc, ValueError):
            st.error('Groq API key is not configured. Set GROQ_API_KEY in platform secrets.')
        else:
            st.error('Unable to solve this problem right now. Please try again.')
