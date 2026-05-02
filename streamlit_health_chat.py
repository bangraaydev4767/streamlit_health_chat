import streamlit as st
from google import genai

# ── PAGE CONFIG ─────────────────────────────────────────────
st.set_page_config(
    page_title="HealthCare AI",
    page_icon="🩺",
    layout="centered"
)

# ── CUSTOM STYLE ────────────────────────────────────────────
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .stChatMessage {
        border-radius: 12px;
        padding: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# ── HEADER ─────────────────────────────────────────────────
st.markdown("## 🩺 HealthCare AI Assistant")
st.caption("Konsultasi kesehatan cepat & cerdas berbasis AI")

st.image(
    "https://img.freepik.com/free-vector/doctor-concept-illustration_114360-1515.jpg",
    use_container_width=True
)

# ── SIDEBAR ────────────────────────────────────────────────
with st.sidebar:
    st.subheader("⚙️ Pengaturan")

    api_key = st.text_input("API Key Gemini", type="password")

    st.markdown("### 🏥 Pilih Topik Konsultasi")
    category = st.selectbox(
        "Kategori",
        ["Umum", "Nutrisi", "Kesehatan Mental", "Olahraga"]
    )

    reset = st.button("🔄 Reset Chat")

# ── VALIDASI API ───────────────────────────────────────────
if not api_key:
    st.info("Masukkan API Key untuk mulai konsultasi", icon="🔑")
    st.stop()

# ── INIT CLIENT ────────────────────────────────────────────
if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=api_key)
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-2.5-flash",
        config={"system_instruction": "Kamu adalah asisten yang selalu menjawab dalam Bahasa Indonesia"}
    )
    st.session_state.messages = []

# ── RESET ─────────────────────────────────────────────────
if reset:
    st.session_state.clear()
    st.rerun()

# ── QUICK ACTION ───────────────────────────────────────────
st.markdown("### 💡 Pertanyaan Cepat")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🤒 Saya demam"):
        prompt = "Saya demam, apa yang harus saya lakukan?"

with col2:
    if st.button("🥗 Diet sehat"):
        prompt = "Berikan tips diet sehat untuk pemula"

with col3:
    if st.button("😴 Susah tidur"):
        prompt = "Kenapa saya susah tidur dan solusinya?"

# ── CHAT HISTORY ───────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🧑‍⚕️" if msg["role"]=="assistant" else "🙂"):
        st.markdown(msg["content"])

# ── INPUT USER ─────────────────────────────────────────────
user_input = st.chat_input("Ceritakan keluhan Anda...")

if user_input:
    prompt = user_input

# ── HANDLE PROMPT ──────────────────────────────────────────
if "prompt" in locals():
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user", avatar="🙂"):
        st.markdown(prompt)

    # Tambahkan konteks kategori
    full_prompt = f"""
    Anda adalah dokter AI profesional.
    Kategori: {category}
    Berikan jawaban yang jelas, aman, dan mudah dipahami.
    Pertanyaan: {prompt}
    """

    response = st.session_state.chat.send_message(full_prompt)

    answer = response.text if hasattr(response, "text") else str(response)

    with st.chat_message("assistant", avatar="🧑‍⚕️"):
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

# ── DISCLAIMER ─────────────────────────────────────────────
st.markdown("---")
st.warning(
    "⚠️ Informasi ini bukan pengganti konsultasi dokter profesional.",
)
