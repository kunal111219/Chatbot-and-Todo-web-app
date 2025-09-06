\
import os
import yaml
import streamlit as st
import openai
from dotenv import load_dotenv

st.set_page_config(page_title="Iron Lady – FAQ Chatbot", layout="wide")

st.title("🤖 Iron Lady – FAQ Chatbot")
st.caption("Answers common questions about Iron Lady leadership programs.")

@st.cache_data
def load_faqs():
    here = os.path.dirname(__file__)
    with open(os.path.join(here, "faqs.yaml"), "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data

data = load_faqs()
FAQS = data.get("faqs", [])
PROGRAMS = data.get("programs", [])

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")
openai.api_key = API_KEY

def keyword_match(question: str):
    q = question.lower().strip()
    best, best_score = None, 0
    for item in FAQS:
        score = sum(1 for kw in item.get("keywords", []) if kw in q)
        if score > best_score:
            best_score, best = score, item
    return best if best_score > 0 else None

def ai_fallback(question: str):
    if not openai.api_key:
        return "AI-generated answer unavailable (missing OPENAI_API_KEY). Please refer to the FAQs above."

    context_lines = ["### Programs"]
    for p in PROGRAMS:
        context_lines.append(
            f"- {p['name']}: duration={p['duration']}; mode={p['mode']}; "
            f"certificate={p['certificate']}; mentors={', '.join(p['mentors'])}"
        )
    context_lines.append("### FAQs")
    for f in FAQS:
        context_lines.append(f"- Q: {f['question']}")
        context_lines.append(f"  A: {f['answer'].strip()}")
    context = "\n".join(context_lines)

    system_prompt = (
        "You are a concise, helpful assistant answering questions about Iron Lady's leadership programs. "
        "Only use the provided context. If unsure, say you don't have that info and suggest contacting careers@iamironlady.com."
    )

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
            ],
            temperature=0.2,
            max_tokens=300
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"AI service error: {e}"


with st.sidebar:
    st.subheader("Programs Overview")
    for p in PROGRAMS:
        st.markdown(f"**{p['name']}**  \nDuration: {p['duration']}  \nMode: {p['mode']}  \nCertificate: {p['certificate']}")

    st.divider()
    st.caption("Have more questions? Email: careers@iamironlady.com")

if "history" not in st.session_state:
    st.session_state.history = []

def add_message(role, content, source=None):
    st.session_state.history.append({"role": role, "content": content, "source": source})

for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("source"):
            st.caption(msg["source"])

prompt = st.chat_input("Ask about programs, duration, mode, certificates, mentors...")
if prompt:
    add_message("user", prompt)
    match = keyword_match(prompt)
    if match:
        answer = match["answer"]
        source = "Answer from FAQ (faqs.yaml)"
    else:
        answer = ai_fallback(prompt)
        source = "AI-generated (with program FAQ context)"
    add_message("assistant", answer, source)

    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        st.markdown(answer)
        st.caption(source)

col1, col2 = st.columns(2)
with col1:
    if st.button("🔄 Reset Chat"):
        st.session_state.history = []
        st.rerun()
with col2:
    if not openai.api_key:
        st.info("Set OPENAI_API_KEY to enable AI fallback.", icon="🔑")