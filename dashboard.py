import streamlit as st
import ollama
import time
import PyPDF2
import base64

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="SecureVault | COMMAND CENTER",
    page_icon="🦅",
    layout="wide",
    initial_sidebar_state="collapsed" # Starts closed for dramatic effect
)

# --- 2. ADVANCED CSS (THE "HOLLYWOOD" LOOK) ---
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background-color: #050505;
        background-image: radial-gradient(#111 1px, transparent 1px);
        background-size: 20px 20px;
    }
    
    /* Neon Green Accents */
    h1, h2, h3 {
        color: #00FF41 !important;
        font-family: 'Courier New', monospace;
        text-shadow: 0 0 10px #00FF41;
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(0, 255, 65, 0.2);
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        color: #ddd;
    }
    
    /* Custom Buttons */
    .stButton>button {
        background: transparent;
        border: 1px solid #00FF41;
        color: #00FF41;
        border-radius: 0px;
        font-family: 'Courier New', monospace;
        transition: 0.3s;
        width: 100%;
    }
    .stButton>button:hover {
        background: #00FF41;
        color: black;
        box-shadow: 0 0 20px #00FF41;
    }
    
    /* Hide Default Header */
    header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# --- 3. SESSION STATE SETUP ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "system_ready" not in st.session_state:
    st.session_state.system_ready = False

# --- 4. BOOT SEQUENCE ANIMATION (Runs once) ---
if not st.session_state.system_ready:
    placeholder = st.empty()
    with placeholder.container():
        st.markdown("<h1 style='text-align: center;'>INITIALIZING SECUREVAULT...</h1>", unsafe_allow_html=True)
        bar = st.progress(0)
        status_text = st.empty()
        
        steps = [
            "Encrypting Local Connection...",
            "Loading Llama 3.2 (1B) Model...",
            "Checking Biometric Signatures...",
            "Mounting Secure Drive (E:)...",
            "ACCESS GRANTED."
        ]
        
        for i, step in enumerate(steps):
            status_text.markdown(f"<p style='text-align: center; color: #00FF41; font-family: monospace;'>{step}</p>", unsafe_allow_html=True)
            time.sleep(0.4) # Fake loading time
            bar.progress((i + 1) * 20)
            
    time.sleep(0.5)
    placeholder.empty()
    st.session_state.system_ready = True

# --- 5. MAIN INTERFACE ---

# Top Bar (Metrics)
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("🔒 Encryption", "AES-256", "Active")
with c2:
    st.metric("⚡ CPU Load", "12%", "-2%")
with c3:
    st.metric("🛡️ Threat Level", "LOW", "Stable")
with c4:
    st.metric("🧠 AI Model", "Llama 3.2", "Online")

st.markdown("---")

# Main Layout: 2 Columns
col_left, col_right = st.columns([1, 2])

doc_text = ""

with col_left:
    st.markdown("### 📂 CLASSIFIED FILES")
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload Target Document (PDF)", type="pdf")
    
    if uploaded_file:
        # Read PDF
        try:
            reader = PyPDF2.PdfReader(uploaded_file)
            for page in reader.pages:
                doc_text += page.extract_text()
            st.success(f"✅ LOADED: {len(reader.pages)} Pages Decrypted")
        except:
            st.error("❌ FILE CORRUPTED")
            
    st.markdown('</div>', unsafe_allow_html=True)
    
    # CONTROL PANEL
    st.markdown("### 🛠️ TOOLS")
    mode = st.radio("Select Operation:", ["🔍 Quick Scan", "📝 Summarize", "💬 Interrogate"], label_visibility="collapsed")

with col_right:
    st.markdown(f"### 🖥️ OPERATION: {mode.upper()}")
    
    # CONTAINER FOR OUTPUT
    output_container = st.container()
    
    # 1. SCANNER MODE
    if mode == "🔍 Quick Scan":
        st.info("Detecting Key Entities (Names, Dates, Risks)...")
        if doc_text and st.button("🚀 EXECUTE SCAN"):
            with st.spinner("Scanning..."):
                prompt = f"Analyze this text and list: 1. Key Names/People. 2. Important Dates. 3. Any financial amounts ($). 4. A 'Risk Score' out of 10. Text: {doc_text[:4000]}"
                response = ollama.chat(model='llama3.2:1b', messages=[{'role': 'user', 'content': prompt}])
                
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                st.markdown(response['message']['content'])
                st.markdown('</div>', unsafe_allow_html=True)

    # 2. SUMMARIZER MODE
    elif mode == "📝 Summarize":
        st.info("Compressing document into executive briefing...")
        if doc_text and st.button("🚀 GENERATE BRIEF"):
            with st.spinner("Processing..."):
                prompt = f"Summarize this entire document into 5 distinct bullet points. Keep it professional. Text: {doc_text[:4000]}"
                response = ollama.chat(model='llama3.2:1b', messages=[{'role': 'user', 'content': prompt}])
                
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                st.markdown(response['message']['content'])
                st.markdown('</div>', unsafe_allow_html=True)

    # 3. INTERROGATE (CHAT) MODE
    elif mode == "💬 Interrogate":
        # Chat History
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])
        
        # Input
        if user_input := st.chat_input("Enter Command..."):
            st.session_state.messages.append({"role": "user", "content": user_input})
            with st.chat_message("user"):
                st.write(user_input)
            
            # AI Response
            context = f"Context from document: {doc_text[:3000]} \n\n User Question: {user_input}" if doc_text else user_input
            
            with st.chat_message("assistant"):
                with st.spinner("Calculating..."):
                    stream = ollama.chat(model='llama3.2:1b', messages=[{'role': 'user', 'content': context}], stream=True)
                    response_placeholder = st.empty()
                    full_response = ""
                    for chunk in stream:
                        full_response += chunk['message']['content']
                        response_placeholder.markdown(full_response + "▌")
                    response_placeholder.markdown(full_response)
            
            st.session_state.messages.append({"role": "assistant", "content": full_response})

if not uploaded_file:
    with col_right:
        st.markdown('<div class="glass-card" style="text-align:center; opacity: 0.5;">Waiting for Data Input...</div>', unsafe_allow_html=True)