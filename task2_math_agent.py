import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from calculator import calculate

@tool
def calculator(expression: str) -> str:
    """Evaluate arithmetic (+,-,*,/,**) or solve a simple equation in x, e.g. 2*x+3=11. Use explicit multiplication and express percentages as fractions over 100."""
    return calculate(expression)


def build_agent():
    load_dotenv()
    key = os.getenv('GROQ_API_KEY', '')
    if not key:
        raise ValueError('Set GROQ_API_KEY in .env or platform secrets before running.')
    model = ChatGroq(
        model=os.getenv('GROQ_MODEL', 'openai/gpt-oss-20b'),
        temperature=0,
        api_key=key,
    )
    return create_agent(model=model, tools=[calculator], system_prompt=(
        'You are a math tutor. Interpret the problem and use the calculator for numerical work. '
        'Explain the equation, calculation and final answer with units in clear teaching steps. '
        'Use previous conversation messages to resolve follow-up questions. Ask for missing '
        'information rather than guessing. Do not claim a calculation succeeded when a tool reports an error.'))


def solve(agent, question, history=None):
    if not question.strip():
        raise ValueError('Enter a math question.')
    messages = list(history or []) + [{'role': 'user', 'content': question}]
    result = agent.invoke({'messages': messages}, config={'recursion_limit': 12})
    answer = result['messages'][-1].content
    if not isinstance(answer, str):
        answer = '\n'.join(block.get('text', '') for block in answer if isinstance(block, dict))
    return answer


if __name__ == '__main__':
    agent = build_agent()
    for question in ['A shop sells 7 books at 45 rupees each. What is the total?',
                     'What is 15 percent of 800?', 'Solve 2*x+3=11.']:
        print(question, '\n', solve(agent, question), '\n')
