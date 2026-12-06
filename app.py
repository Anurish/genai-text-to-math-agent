import os
import streamlit as st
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
        st.error(f'Unable to solve: {type(exc).__name__}. Check your API configuration and try again.')
