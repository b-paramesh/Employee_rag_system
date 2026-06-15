import streamlit as st

st.set_page_config(
    page_title="Employee Handbook Assistant",
    page_icon="📋",
    layout="centered",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    .stApp { font-family: 'Inter', sans-serif; }

    .header-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 16px;
        padding: 2.5rem 2rem;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 10px 40px rgba(102, 126, 234, 0.3);
    }
    .header-container h1 {
        color: white; font-size: 2rem; font-weight: 700;
        margin: 0; letter-spacing: -0.02em;
    }
    .header-container p {
        color: rgba(255,255,255,0.85); font-size: 1rem;
        margin: 0.5rem 0 0 0;
    }

    .user-bubble {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white; padding: 1rem 1.25rem;
        border-radius: 18px 18px 4px 18px;
        margin: 0.5rem 0; max-width: 85%; margin-left: auto;
        font-size: 0.95rem; line-height: 1.5;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.25);
    }
    .assistant-bubble {
        background: #f0f2f6; color: #1a1a2e;
        padding: 1rem 1.25rem;
        border-radius: 18px 18px 18px 4px;
        margin: 0.5rem 0; max-width: 85%;
        font-size: 0.95rem; line-height: 1.6;
        border: 1px solid #e0e3eb;
    }

    .label-row {
        display: flex; align-items: center; gap: 0.4rem;
        margin-bottom: 0.2rem; font-weight: 600; font-size: 0.8rem;
        text-transform: uppercase; letter-spacing: 0.05em;
    }
    .label-user { justify-content: flex-end; color: #667eea; }
    .label-assistant { color: #555; }

    .stats-row { display: flex; gap: 1rem; margin: 1rem 0 1.5rem 0; }
    .stat-card {
        flex: 1; background: white; border: 1px solid #e8eaed;
        border-radius: 12px; padding: 1rem; text-align: center;
    }
    .stat-card .stat-icon { font-size: 1.5rem; }
    .stat-card .stat-value { font-size: 1.4rem; font-weight: 700; color: #1a1a2e; margin: 0.25rem 0; }
    .stat-card .stat-label { font-size: 0.75rem; color: #888; text-transform: uppercase; }

    .footer-text {
        text-align: center; color: #aaa; font-size: 0.75rem;
        margin-top: 2rem; padding: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="header-container">
    <h1>📋 Employee Handbook Assistant</h1>
    <p>Ask any question about company policies, benefits, leave, payroll & more</p>
</div>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

total_q = len([m for m in st.session_state.messages if m["role"] == "user"])
st.markdown(f"""
<div class="stats-row">
    <div class="stat-card">
        <div class="stat-icon">💬</div>
        <div class="stat-value">{total_q}</div>
        <div class="stat-label">Questions Asked</div>
    </div>
    <div class="stat-card">
        <div class="stat-icon">📄</div>
        <div class="stat-value">9</div>
        <div class="stat-label">Documents Loaded</div>
    </div>
    <div class="stat-card">
        <div class="stat-icon">🤖</div>
        <div class="stat-value">Llama 3.1</div>
        <div class="stat-label">AI Model (Groq)</div>
    </div>
</div>
""", unsafe_allow_html=True)

if not st.session_state.messages:
    st.markdown("#### 💡 Try asking...")
    suggestions = [
        "What are the employee benefits offered?",
        "What is the remote work policy?",
        "How do I apply for leave?",
        "What is the travel reimbursement policy?",
        "How does the performance review process work?",
        "What are the security policies?",
    ]
    cols = st.columns(2)
    for i, s in enumerate(suggestions):
        with cols[i % 2]:
            if st.button(s, key=f"sug_{i}", use_container_width=True):
                st.session_state.pending_question = s
                st.rerun()

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"""
        <div class="label-row label-user">🧑 You</div>
        <div class="user-bubble">{msg["content"]}</div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="label-row label-assistant">🤖 Assistant</div>
        <div class="assistant-bubble">{msg["content"]}</div>
        """, unsafe_allow_html=True)

st.markdown("---")
query = st.text_input(
    "Type your question here...",
    placeholder="e.g. What is the leave policy?",
    label_visibility="collapsed",
    key="user_input",
)

# Handle suggestion click
if hasattr(st.session_state, "pending_question") and st.session_state.pending_question:
    query = st.session_state.pending_question
    st.session_state.pending_question = None


if query:
    st.session_state.messages.append({"role": "user", "content": query})

    st.markdown(f"""
    <div class="label-row label-user">🧑 You</div>
    <div class="user-bubble">{query}</div>
    """, unsafe_allow_html=True)

    with st.spinner("🔍 Searching handbook & generating answer..."):
        try:
            from rag import ask_question
            answer = ask_question(query)
        except Exception as e:
            answer = f"❌ Error: {str(e)}"

    st.session_state.messages.append({"role": "assistant", "content": answer})

    st.markdown(f"""
    <div class="label-row label-assistant">🤖 Assistant</div>
    <div class="assistant-bubble">{answer}</div>
    """, unsafe_allow_html=True)

    st.rerun()

with st.sidebar:
    st.markdown("### ⚙️ Settings")
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.markdown("""
    **How it works:**
    1. Your question is matched against 9 policy documents
    2. The top 3 relevant sections are retrieved
    3. Llama 3.1 (via Groq) generates an answer based only on those sections
    """)

st.markdown("""
<div class="footer-text">
    Powered by LangChain · FAISS · Groq (Llama 3.1) · Streamlit<br>
    Answers are generated from company handbook documents only.
</div>
""", unsafe_allow_html=True)