import streamlit as st
from sentence_transformers import SentenceTransformer
import pandas as pd
import faiss
import numpy as np
import sqlite3
import re

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(page_title="AI Medical Assistant", layout="wide")

# ---------------- TITLE ---------------- #
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🩺 AI Medical Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Medical Chatbot using RAG</p>", unsafe_allow_html=True)

# ---------------- SIDEBAR ---------------- #
st.sidebar.title("⚙️ Controls")
show_db = st.sidebar.checkbox("📊 Show Knowledge Base")

# ---------------- LOAD MODEL ---------------- #
@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

model = load_model()

# ---------------- LOAD DATABASE ---------------- #
@st.cache_data
def load_data():
    try:
        conn = sqlite3.connect("medical.db")
        df = pd.read_sql_query("SELECT * FROM medical_knowledge", conn)
        conn.close()
        return df
    except:
        return pd.DataFrame()

df = load_data()

# ---------------- FALLBACK ---------------- #
if df.empty:
    st.warning("⚠️ Database empty. Using demo data.")
    df = pd.DataFrame([{
        "Disease": "Fever",
        "Symptoms": "high temperature, chills, sweating",
        "Description": "Fever is a temporary rise in body temperature.",
        "Treatment": "Rest and hydration"
    }])

# ---------------- SHOW DATABASE ---------------- #
if show_db:
    st.subheader("📊 Knowledge Base Preview")
    st.write("Total Records:", len(df))

    if len(df) > 1000:
        st.warning("Large dataset loaded. Showing only first 50 rows.")

    st.dataframe(df.head(50))

# ---------------- FAST SAMPLING ---------------- #
df_small = df.sample(min(500, len(df)), random_state=42)

# ---------------- PREPARE DOCUMENTS ---------------- #
documents = []
for _, row in df_small.iterrows():
    text = (
        f"Disease: {row['Disease']}. "
        f"Symptoms: {row['Symptoms']}. "
        f"Description: {row['Description']}. "
        f"Treatment: {row['Treatment']}."
    )
    documents.append(text)

# ---------------- BUILD INDEX ---------------- #
@st.cache_resource
def build_index(docs):
    embeddings = model.encode(docs)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))
    return index

index = None

# ---------------- CHAT UI ---------------- #
st.markdown("### 💬 Medical Chatbot")
st.info("💡 Ask about symptoms, diseases, or treatments")

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- INPUT ---------------- #
prompt = st.text_input("💬 Ask your medical question here")
send = st.button("Ask")

# ---------------- PROCESS QUERY ---------------- #
if send and prompt:

    st.session_state.messages.append({"role": "user", "content": prompt})

    query_lower = prompt.lower()

    # 🔥 CLEAN KEYWORDS
    keywords = re.sub(r'[^a-zA-Z ]', '', query_lower).split()
    stopwords = ["what", "is", "the", "of", "for", "and", "are", "symptoms", "treatment"]
    keywords = [word for word in keywords if word not in stopwords]

    matched_rows = pd.DataFrame()

    # ✅ STEP 1: EXACT MATCH (VERY IMPORTANT FIX)
    for word in keywords:
        temp = df[df['Disease'].str.lower() == word]
        if len(temp) > 0:
            matched_rows = temp
            break

    # ✅ STEP 2: PARTIAL MATCH
    if matched_rows.empty:
        for word in keywords:
            temp = df[df['Disease'].str.lower().str.contains(word, na=False)]
            if len(temp) > 0:
                matched_rows = temp
                break

    # ✅ STEP 3: SYMPTOM MATCH
    if matched_rows.empty:
        for word in keywords:
            temp = df[df['Symptoms'].str.lower().str.contains(word, na=False)]
            if len(temp) > 0:
                matched_rows = temp
                break

    # ✅ STEP 4: RAG FALLBACK
    if not matched_rows.empty:
        row = matched_rows.iloc[0]
    else:
        if index is None:
            index = build_index(documents)

        query_embedding = model.encode([prompt])
        D, I = index.search(query_embedding, k=1)
        row = df_small.iloc[I[0][0]]

    # ---------------- SMART RESPONSE ---------------- #
    if "symptom" in query_lower:
        response = (
            f"🧠 **{row['Disease']}**\n\n"
            f"📌 **Symptoms:**\n{row['Symptoms']}\n\n"
            f"⚠️ Please consult a healthcare professional."
        )
    elif "treatment" in query_lower:
        response = (
            f"🧠 **{row['Disease']}**\n\n"
            f"💊 **Treatment:**\n{row['Treatment']}\n\n"
            f"⚠️ Please consult a healthcare professional."
        )
    else:
        response = (
            f"🧠 **{row['Disease']}**\n\n"
            f"📌 **Description:**\n{row['Description']}\n\n"
            f"💊 **Treatment:**\n{row['Treatment']}\n\n"
            f"⚠️ Please consult a healthcare professional."
        )

    st.session_state.messages.append({"role": "assistant", "content": response})

# ---------------- DISPLAY CHAT ---------------- #
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])