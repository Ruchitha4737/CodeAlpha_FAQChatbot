import streamlit as st

from chatbot import FAQBot

st.set_page_config(page_title="AI FAQ Chatbot", page_icon="💬")
st.title("AI FAQ Chatbot")


@st.cache_resource
def load_bot():
    return FAQBot()


bot = load_bot()
history = st.session_state.setdefault("history", [])
if not history:
    history.append(("assistant", "Ask me a question about AI or machine learning."))

if question := st.chat_input("Type your question"):
    answer, score = bot.reply(question)
    if score >= bot.threshold:
        answer += f"\n\n*Match score: {score:.2f}*"
    history += [("user", question), ("assistant", answer)]

for role, message in history:
    st.chat_message(role).write(message)
