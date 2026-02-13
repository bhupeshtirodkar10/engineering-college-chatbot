import streamlit as st
from chatbot import get_response

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Engineering College Assistant",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Top yellow navbar */
.navbar {
    background-color: #f4c300;
    padding: 12px 30px;
    font-weight: bold;
    font-size: 18px;
}

/* Hero banner */
.hero-container {
    background-image: url("https://images.unsplash.com/photo-1562774053-701939374585");
    background-size: cover;
    background-position: center;
    padding: 120px 20px;
    text-align: center;
}

/* Hero title text */
.hero-title {
    font-size: 48px;
    font-weight: bold;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- NAVBAR ----------------
st.markdown(
    '<div class="navbar">ENGINEERING COLLEGE | Admissions Academics Placements Research Contact</div>',
    unsafe_allow_html=True
)

# ---------------- HERO SECTION ----------------
st.markdown(
    '<div class="hero-container"><div class="hero-title">Start your engineering journey here</div></div>',
    unsafe_allow_html=True
)

st.markdown("---")

# ---------------- CHATBOT TITLE ----------------
st.header("🎓 Student Help Chatbot")
st.write("Select a category or ask your own question below.")

# ---------------- CATEGORY DATA ----------------
categories = {
    "Admissions": [
        "How to apply for admission?",
        "What documents required?",
        "Is entrance exam required?"
    ],
    "Departments": [
        "Which engineering branches are available?",
        "Is AI and Data Science branch available?",
        "Is Computer Engineering available?"
    ],
    "Placements": [
        "Does college provide placement?",
        "Which companies visit for placement?",
        "Is placement training provided?"
    ],
    "Hostel": [
        "Is hostel available?",
        "Is mess available?"
    ],
    "Facilities": [
        "Is WiFi available in campus?",
        "Is library available?",
        "Is sports facility available?"
    ]
}

# ---------------- DROPDOWN ----------------
selected_category = st.selectbox("Choose Category", list(categories.keys()))

# ---------------- QUESTIONS ----------------
st.subheader("Frequently Asked Questions")

for q in categories[selected_category]:
    if st.button(q):
        st.success(get_response(q))

st.markdown("---")

# ---------------- FREE TEXT QUESTION ----------------
user_input = st.text_input("Or type your own question:")

if st.button("Get Answer"):
    if user_input.strip():
        st.success(get_response(user_input))
    else:
        st.warning("Please enter a question.")

# ---------------- FOOTER ----------------
st.markdown(
    "<hr><center>© 2026 Engineering College • AI Powered Student Assistant</center>",
    unsafe_allow_html=True
)
