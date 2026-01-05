import streamlit as st
import os
import re
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="TalentScout Hiring Assistant")

st.title("🤖 TalentScout – Hiring Assistant")

# Initialize session state
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.data = {}
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I’m TalentScout, your hiring assistant. What is your full name?"
        }
    ]

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Type your response here...")

# --------- VALIDATION FUNCTIONS ---------

def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def is_valid_phone(phone):
    return phone.isdigit() and 10 <= len(phone) <= 15

# --------- LLM FUNCTION ---------

def generate_questions(tech_stack):
    prompt = f"""
You are a senior technical interviewer.

For each technology listed below, generate 3–5 interview questions.
Cover fundamentals and real-world usage.

Format:
Technology: <name>
1. Question
2. Question
3. Question

Tech Stack:
{tech_stack}
"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a professional technical interviewer."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content


if user_input:
    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # Exit keywords
    if user_input.lower() in ["exit", "quit", "bye"]:
        st.session_state.messages.append(
            {"role": "assistant", "content": "Thank you for your time. Goodbye!"}
        )
        st.rerun()

    # --------- CONVERSATION FLOW ---------

    if st.session_state.step == 0:
        st.session_state.data["name"] = user_input
        reply = "Thanks! What is your email address?"
        st.session_state.step = 1

    elif st.session_state.step == 1:
        if not is_valid_email(user_input):
            reply = "❌ That doesn’t look like a valid email. Please enter a valid email address."
        else:
            st.session_state.data["email"] = user_input
            reply = "Great! Please share your phone number."
            st.session_state.step = 2

    elif st.session_state.step == 2:
        if not is_valid_phone(user_input):
            reply = "❌ Please enter a valid phone number (digits only, 10–15 characters)."
        else:
            st.session_state.data["phone"] = user_input
            reply = "How many years of experience do you have?"
            st.session_state.step = 3

    elif st.session_state.step == 3:
        st.session_state.data["experience"] = user_input
        reply = "What position are you applying for?"
        st.session_state.step = 4

    elif st.session_state.step == 4:
        st.session_state.data["position"] = user_input
        reply = "What is your current location?"
        st.session_state.step = 5

    elif st.session_state.step == 5:
        st.session_state.data["location"] = user_input
        reply = "Please list your tech stack (languages, frameworks, tools)."
        st.session_state.step = 6

    elif st.session_state.step == 6:
        st.session_state.data["tech_stack"] = user_input

        st.session_state.messages.append(
            {"role": "assistant", "content": "Thanks! Generating technical questions for you..."}
        )

        questions = generate_questions(user_input)

        st.session_state.messages.append(
            {"role": "assistant", "content": questions}
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": "That’s all for now! Our recruitment team will contact you soon."
            }
        )

        st.session_state.step = 7
        st.rerun()

    else:
        reply = "I didn’t quite understand that. Please answer the question or type 'exit' to quit."

    # Save assistant reply
    if st.session_state.step < 7:
        st.session_state.messages.append(
            {"role": "assistant", "content": reply}
        )
        st.rerun()
