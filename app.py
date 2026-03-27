import streamlit as st
import random

# --- CONFIGURAZIONE PAGINA (Estetica) ---
st.set_page_config(page_title="IELTS 7.0+ Trainer", page_icon="🎓", layout="centered")

# --- DATABASE PAROLE ---
vocab = {
    "Good": ["beneficial", "advantageous", "favorable"],
    "Bad": ["detrimental", "adverse", "harmful"],
    "Big": ["substantial", "significant", "considerable"],
    "Small": ["marginal", "negligible", "minor"],
    "Many": ["numerous", "a multitude of", "countless"],
    "Think": ["maintain", "assert", "advocate"],
    "Show": ["illustrate", "demonstrate", "reveal"],
    "Change": ["modify", "alter", "transform"],
    "Problem": ["issue", "dilemma", "obstacle"],
    "Result": ["consequence", "outcome", "repercussion"],
    "Idea": ["concept", "notion", "perspective"],
    "Help": ["assist", "facilitate", "support"],
    "Use": ["utilize", "employ", "harness"],
    "Make": ["produce", "generate", "formulate"],
    "Find": ["discover", "ascertain", "identify"],
    "Important": ["crucial", "paramount", "pivotal"],
    "People": ["individuals", "citizens", "the public"]
} # (Puoi aggiungere le altre 50 copiandole dal dizionario di prima)

# --- INIZIALIZZAZIONE MEMORIA (Session State) ---
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'current_word' not in st.session_state:
    st.session_state.current_word = random.choice(list(vocab.keys()))
if 'feedback' not in st.session_state:
    st.session_state.feedback = ""

# --- STILE CSS PERSONALIZZATO ---
st.markdown("""
    <style>
    .big-font { font-size:60px !important; font-weight: 900; color: #FF4B4B; text-align: center; margin-bottom: 30px;}
    .score-box { background-color: #f0f2f6; padding: 15px; border-radius: 10px; text-align: center; font-size: 20px; font-weight: bold;}
    </style>
    """, unsafe_allow_html=True)

# --- INTERFACCIA GRAFICA ---
st.title("🎓 IELTS Band 7.0+ Vocabulary Trainer")
st.markdown("---")

# Layout a due colonne (Sinistra per il testo, Destra per il punteggio)
col1, col2 = st.columns([3, 1])
with col1:
    st.markdown("### Traduci questa parola banale in un termine accademico:")
with col2:
    st.markdown(f"<div class='score-box'>🔥 Punteggio: {st.session_state.score}</div>", unsafe_allow_html=True)

# La parola da tradurre bella in grande
st.markdown(f"<div class='big-font'>{st.session_state.current_word.upper()}</div>", unsafe_allow_html=True)

# Form per la risposta
with st.form(key='vocab_form', clear_on_submit=True):
    user_input = st.text_input("La tua risposta:", placeholder="Scrivi qui la parola IELTS...").strip().lower()
    submit_button = st.form_submit_button(label="Invia Risposta 🚀", use_container_width=True)

# --- LOGICA DEL GIOCO ---
if submit_button:
    if not user_input:
        st.warning("⚠️ Ehi, non hai scritto nulla!")
    elif user_input in vocab[st.session_state.current_word]:
        st.session_state.score += 1
        st.success(f"✅ BAM! Esatto! ('{user_input}' è da Band 7.5+)")
        # Sceglie una nuova parola
        st.session_state.current_word = random.choice(list(vocab.keys()))
        time.sleep(1) # Piccola pausa scenica
        st.rerun() # Ricarica la pagina automaticamente
    else:
        st.error(f"❌ Mmh, '{user_input}' non è abbastanza cool o è sbagliata. Riprova!")
