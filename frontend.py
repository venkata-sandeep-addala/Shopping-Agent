import streamlit as st

from main import agent

st.set_page_config(page_title='Shopping Assistant', page_icon=':shopping_cart:', layout='centered')
st.title('Shopping Assistant')


with st.sidebar:
    st.subheader('Chat History')
    if st.button('Clear Chat'):
        st.session_state.pop('messages', None)
        st.rerun()

if 'messages' not in st.session_state:
    st.session_state['messages'] = [{
        'role':'assistant',
        'content': "Hello, I'm your Shopping Assistant. Ask me what you want to order."
    }]

for message in st.session_state['messages']:
    role = st.chat_message(message['role'])
    with role:
        st.markdown(message['content'])
        
user_input = st.chat_input('Ask your Question')

if user_input:
    st.session_state['messages'].append({
        'role': 'user',
        'content': user_input
    })

    with st.chat_message('user'):
        st.markdown(user_input)
    
    with st.chat_message('assistant'):
        with st.spinner('Generating response......'):
            response = agent.invoke({'messages': st.session_state['messages']})
            assistant_message = response['messages'][-1]
            st.session_state['messages'].append({
                'role': 'assistant',
                'content': assistant_message.content
            })
            st.markdown(assistant_message.content)