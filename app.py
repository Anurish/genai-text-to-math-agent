import os
import streamlit as st
from openai import APIConnectionError, AuthenticationError, RateLimitError
from task2_math_agent import build_agent, solve

try:
    if 'OPENAI_API_KEY' in st.secrets:
        os.environ['OPENAI_API_KEY'] = st.secrets['OPENAI_API_KEY']
except Exception:
    # Local .env configuration remains available when Streamlit secrets are not configured.
    pass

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
                'OpenAI quota or rate limit reached. Add billing/credits or wait for '
                'the rate limit to reset, then try again.'
            )
        elif isinstance(exc, AuthenticationError):
            st.error('OpenAI authentication failed. Verify the OPENAI_API_KEY secret.')
        elif isinstance(exc, APIConnectionError):
            st.error('Unable to reach OpenAI. Check your connection and try again.')
        elif isinstance(exc, ValueError):
            st.error('OpenAI API key is not configured. Set OPENAI_API_KEY in platform secrets.')
        else:
            st.error('Unable to solve this problem right now. Please try again.')
