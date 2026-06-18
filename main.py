import os
from dotenv import load_dotenv
import streamlit as st

os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
os.environ['LANGSMITH_API_KEY'] = st.secrets["LANGSMITH_API_KEY"]
os.environ['LANGSMITH_PROJECT'] = st.secrets["LANGSMITH_PROJECT"]
os.environ['LANGSMITH_TRACING'] = st.secrets["LANGSMITH_TRACING"]
os.environ['LANGSMITH_ENDPOINT'] = st.secrets["LANGSMITH_ENDPOINT"]

load_dotenv()

from langchain.agents import create_agent
from langchain_groq import ChatGroq

from prompts import SYSTEM_PROMPT
from tools import *

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

agent = create_agent(
    llm,
    tools=[get_product_by_category, get_product_rating, place_order],
    system_prompt=SYSTEM_PROMPT,
)


def main():
    print("Hello from shopping-agent!")
    print()
    messages = []
    while True:
        user_input = input('User: ')
        if user_input in ['exit', 'close']:
            break
        
        messages.append({'role':'user', 'content': user_input})
        response = agent.invoke(
            {"messages": messages}
        )
        
        assistant_message = response['messages'][-1]
        messages.append(assistant_message)
        
        print('Assistant: ', assistant_message.content)


if __name__ == "__main__":
    main()
