
import streamlit as st

from config import APP_NAME, APP_DESCRIPTION, DEFAULT_MODEL
from llm import generate_response
from utils.history import create_conversation, add_message


# --------------------------------------------------
# MODELES DISPONIBLES
# --------------------------------------------------

MODEL_OPTIONS = [
    "qwen2.5:1.5b",
    "qwen2.5:0.5b"
]


# --------------------------------------------------
# CONFIGURATION DE LA PAGE
# --------------------------------------------------

st.set_page_config(
    page_title=APP_NAME,
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# DESIGN CSS
# --------------------------------------------------

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0b1020, #111827);
        color: #f8fafc;
    }

    [data-testid="stSidebar"] {
        background: #101729;
        border-right: 1px solid #26334d;
    }

    .main-title {
        font-size: 42px;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(90deg, #8b5cf6, #38bdf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 16px;
        margin-bottom: 35px;
    }

    .welcome-card {
        background: #172238;
        border: 1px solid #334155;
        border-radius: 18px;
        padding: 25px;
        text-align: center;
        margin: 30px auto;
        max-width: 650px;
    }

    .welcome-card h3 {
        color: #e2e8f0;
    }

    .welcome-card p {
        color: #94a3b8;
    }

    .stChatMessage {
        border-radius: 15px;
    }

    .stChatInput textarea {
        border-radius: 15px;
    }

    .sidebar-title {
        color: #a78bfa;
        font-size: 25px;
        font-weight: bold;
        margin-bottom: 5px;
    }

    .sidebar-subtitle {
        color: #94a3b8;
        font-size: 12px;
        margin-bottom: 25px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# INITIALISATION DES CONVERSATIONS
# --------------------------------------------------

if "conversations" not in st.session_state:
    first_conversation = create_conversation()
    st.session_state.conversations = [first_conversation]
    st.session_state.active_id = first_conversation["id"]


def get_active_conversation():
    for conversation in st.session_state.conversations:
        if conversation["id"] == st.session_state.active_id:
            return conversation
    return None


# --------------------------------------------------
# BARRE LATERALE
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">✨ NOVA AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">Votre intelligence artificielle</div>',
        unsafe_allow_html=True
    )

    # Nouvelle conversation
    if st.button(
        "＋ Nouvelle conversation",
        use_container_width=True
    ):
        new_conversation = create_conversation()
        st.session_state.conversations.insert(0, new_conversation)
        st.session_state.active_id = new_conversation["id"]
        st.rerun()

    st.divider()

    # Historique
    st.markdown("### 🕘 Historique")

    for conversation_item in st.session_state.conversations:

        title = conversation_item["title"]

        if st.button(
            title,
            key=conversation_item["id"],
            use_container_width=True
        ):
            st.session_state.active_id = conversation_item["id"]
            st.rerun()

    st.divider()

    # Paramètres
    st.markdown("### ⚙️ Paramètres")

    selected_model = st.selectbox(
        "Choisir le modèle LLM",
        options=MODEL_OPTIONS,
        index=MODEL_OPTIONS.index(DEFAULT_MODEL)
    )

    st.caption(f"Modèle actif : {selected_model}")
    st.caption("Moteur : Ollama")
    st.caption("Version : 1.0")


# --------------------------------------------------
# ESPACE PRINCIPAL
# --------------------------------------------------

st.markdown(
    f'<div class="main-title">{APP_NAME}</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="subtitle">{APP_DESCRIPTION}</div>',
    unsafe_allow_html=True
)


conversation = get_active_conversation()

if conversation is None:
    st.error("Impossible de charger cette conversation.")
    st.stop()


# --------------------------------------------------
# ACTIONS SUR LA CONVERSATION
# --------------------------------------------------

if conversation["messages"]:

    if st.button("🗑️ Réinitialiser cette conversation"):
        conversation["messages"] = []
        conversation["title"] = "Nouvelle conversation"
        st.rerun()


# --------------------------------------------------
# MESSAGE DE BIENVENUE
# --------------------------------------------------

if not conversation["messages"]:

    st.markdown("""
    <div class="welcome-card">
        <h3>👋 Bienvenue sur NOVA AI</h3>
        <p>
            Votre assistant intelligent est prêt à vous accompagner.
            Posez une question, demandez une explication
            ou explorez une nouvelle idée.
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# AFFICHAGE DES MESSAGES
# --------------------------------------------------

for message in conversation["messages"]:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------------------------
# ENVOI ET GENERATION DES REPONSES
# --------------------------------------------------

prompt = st.chat_input("Écrivez votre message à NOVA AI...")

if prompt:

    add_message(conversation, "user", prompt)

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("NOVA AI réfléchit..."):

            response = generate_response(
                conversation["messages"],
                model=selected_model
            )

        st.markdown(response)

    add_message(conversation, "assistant", response)

    st.rerun()
