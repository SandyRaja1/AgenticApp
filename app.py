import streamlit as st
import time

st.set_page_config(page_title="CRM Agent", page_icon="🤖", layout="wide")

# -----------------------
# Improved Readable Styling
# -----------------------
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #141e30, #243b55);
}

/* Header */
.main-title {
    font-size: 40px;
    font-weight: 700;
    text-align: center;
    color: white;
    margin-bottom: 10px;
}

/* Chat container */
.chat-wrapper {
    background: rgba(255,255,255,0.05);
    padding: 25px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
}

/* User message bubble */
div[data-testid="stChatMessageContent"]:has(span:contains("user")) {
    background-color: #007bff !important;
    color: white !important;
    border-radius: 15px !important;
    padding: 12px !important;
}

/* Assistant message bubble */
div[data-testid="stChatMessageContent"] {
    color: white !important;
}

/* Fix markdown text visibility */
.stMarkdown, .stText, .stWrite {
    color: white !important;
}

/* Buttons */
.stButton>button {
    border-radius: 10px;
    background: #00c6ff;
    color: black;
    font-weight: bold;
}

.stButton>button:hover {
    background: #0072ff;
    color: white;
    transition: 0.3s;
}

/* Inputs */
.stTextInput>div>div>input {
    color: black !important;
}

/* Chat input */
.stChatInputContainer {
    background-color: white !important;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------
# Session State
# -----------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "show_contact_modal" not in st.session_state:
    st.session_state.show_contact_modal = False


# -----------------------
# Contact Modal
# -----------------------
@st.dialog("Create Contact")
def contact_modal():

    st.subheader("Enter Contact Details")

    col1, col2 = st.columns(2)

    with col1:
        first_name = st.text_input("First Name")

    with col2:
        last_name = st.text_input("Last Name")

    email = st.text_input("Email")

    if st.button("Save Contact"):
        st.session_state.messages.append({
            "role": "assistant",
            "content": f"✅ Contact **{first_name} {last_name}** created successfully!"
        })

        time.sleep(0.5)
        st.session_state.show_contact_modal = False
        st.rerun()


# -----------------------
# Header
# -----------------------
st.markdown('<div class="main-title">🤖 AI CRM Assistant</div>', unsafe_allow_html=True)
st.write("")

# Quick Actions
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("Create Contact"):
        st.session_state.show_contact_modal = True

with col2:
    st.button("Create Lead")

with col3:
    st.button("Create Case")

with col4:
    st.button("Update Opportunity")

st.write("")

# -----------------------
# Chat Section
# -----------------------
st.markdown('<div class="chat-wrapper">', unsafe_allow_html=True)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

st.markdown('</div>', unsafe_allow_html=True)

# -----------------------
# Chat Input
# -----------------------
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    if "create contact" in user_input.lower():
        st.session_state.show_contact_modal = True
    else:
        with st.spinner("Thinking..."):
            time.sleep(1)

        response = f"I understood: **{user_input}**\n\nHow can I assist you further?"
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

    st.rerun()

# -----------------------
# Show Modal
# -----------------------
if st.session_state.show_contact_modal:
    contact_modal()