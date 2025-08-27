import streamlit as st
import random
import requests

def check_ollama_connection():
    """Check if Ollama is running locally."""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=3)
        return response.status_code == 200
    except:
        return False

def query_ollama(prompt, model="llama3.2"):
    """Query Ollama local model."""
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "num_predict": 100,
                    "stop": ["Manager:", "CSR:", "\n\n"]
                }
            },
            timeout=30
        )
        if response.status_code == 200:
            result = response.json().get("response", "").strip()
            return clean_response(result)
        else:
            return ""
    except Exception as e:
        st.error(f"Ollama error: {e}")
        return ""

def clean_response(response):
    """Clean up generated response."""
    if not response:
        return ""
    markers = ["CSR:", "Manager:", "\nCSR:", "\nManager:", "Human:", "Assistant:"]
    for marker in markers:
        if marker in response:
            parts = response.split(marker)
            response = parts[-1].strip()
    response = response.replace("</s>", "").replace("<|endoftext|>", "")
    response = response.strip('"\'')
    words = response.split()
    if len(words) > 30:
        response = " ".join(words[:30]) + "..."
    if len(words) < 3:
        return ""
    return response

def get_fallback_response():
    """Fallback responses."""
    responses = [
        "That's helpful! But what if the customer says they can't pay right now?",
        "Sometimes customers get defensive. How do I keep things positive?",
        "Should I offer payment plans immediately or wait for them to ask?",
        "How often should I follow up with customers who promise to pay?",
        "What documentation should I keep for late payment reasons?",
        "How can I tell who truly can't pay versus who just won't pay?",
        "What if a customer hangs up? Should I call back immediately?",
        "How do I handle partial payments that aren't the full amount?",
        "Should I be firmer with repeat late payers?",
        "What's the best time to call about overdue payments?"
    ]
    return random.choice(responses)

# Streamlit Configuration
st.set_page_config(page_title="PAR90 Local Chat", layout="centered")
st.title("🏦 PAR90 Coaching Chat - Local AI (Ollama Only)")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "CSR", "content": "Hi Manager! I'm your CSR and I'm struggling with collecting overdue payments. Can you give me some advice?"}
    ]
if "processing" not in st.session_state:
    st.session_state.processing = False

# Sidebar: Model selection and status
with st.sidebar:
    st.header("🔧 Setup")
    ollama_available = check_ollama_connection()
    if ollama_available:
        st.success("✅ Ollama is running!")
        use_ollama = st.checkbox("Use Ollama", value=True)
        ollama_model = st.selectbox(
            "Ollama Model:",
            ["llama3.2", "llama2", "codellama", "mistral"],
            help="Make sure the model is installed: ollama pull model_name"
        )
    else:
        st.error("❌ Ollama not detected")
        use_ollama = False
        ollama_model = "llama3.2"
        with st.expander("🚀 How to setup Ollama"):
            st.markdown("""
            **Easy Setup:**
            1. Download from https://ollama.ai
            2. Install and run Ollama
            3. Open your terminal and run:
               ```
               ollama pull llama3.2
               ```
            4. Refresh this page!
            """)
    st.markdown("---")
    st.markdown("**Active Model:**")
    if ollama_available and use_ollama:
        st.info(f"🦙 Ollama ({ollama_model})")
    else:
        st.warning("💡 Fallback responses only (AI unavailable).")

# Main chat interface
st.markdown("### 💬 Coaching Session")
for i, msg in enumerate(st.session_state.messages):
    if msg["role"] == "CSR":
        st.markdown(f"**🏦 CSR:** {msg['content']}")
    else:
        st.markdown(f"**👔 Manager:** {msg['content']}")

# Input form to prevent rerun loops
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Your advice:", placeholder="Type your coaching advice here...")
    submit_button = st.form_submit_button("Send 💬")

# Only process when form is submitted
if submit_button and user_input and not st.session_state.processing:
    st.session_state.processing = True
    st.session_state.messages.append({"role": "Manager", "content": user_input})

    recent_messages = st.session_state.messages[-4:]
    conversation = "You are a Customer Service Representative at a microfinance branch seeking help with debt collection from your manager.\n\n"
    for msg in recent_messages:
        role = "CSR" if msg["role"] == "CSR" else "Manager"
        conversation += f"{role}: {msg['content']}\n"
    conversation += "CSR:"

    with st.spinner("🤖 CSR is responding..."):
        ai_response = ""
        response_source = ""
        if ollama_available and use_ollama:
            ai_response = query_ollama(conversation, ollama_model)
            response_source = f"Ollama ({ollama_model})"
        if not ai_response or len(ai_response.split()) < 3:
            ai_response = get_fallback_response()
            response_source = "Fallback"
    st.session_state.messages.append({"role": "CSR", "content": ai_response})

    # Show response source to user
    if response_source == "Fallback":
        st.warning("⚠️ Using simulated response - setup Ollama for better responses.")
    else:
        st.success(f"✅ Response from: {response_source}")

    st.session_state.processing = False
    st.rerun()
elif not submit_button:
    st.session_state.processing = False

# Control buttons
col1, col2 = st.columns(2)
with col1:
    if st.button("🔄 New Session"):
        st.session_state.messages = [
            {"role": "CSR", "content": "Hi Manager! I'm your CSR and I'm struggling with collecting overdue payments. Can you give me some advice?"}
        ]
        st.session_state.processing = False
        st.rerun()
with col2:
    if st.button("🔄 Refresh Status"):
        st.rerun()

st.markdown("---")
st.markdown("*Tip: Setup Ollama and pull your preferred model for true local AI coaching experience!*")
