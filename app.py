
import streamlit as st
import os

# RAG imports
from rag.rag_chain import get_answer
from rag.loader import load_document
from rag.splitter import split_documents
from rag.vectorstore import create_vectorstore

# =========================
# STREAMLIT CONFIG
# =========================
st.set_page_config(
    page_title="AI Wealth Planner",
    layout="wide"
)

# =========================
# TITLE
# =========================
st.title("💰 AI-Powered 15-Year Wealth Planning System (Offline AI)")

st.markdown("""
This system helps you:
- Understand SIPs, Mutual Funds, Stocks
- Build long-term investment plans
- Use AI trained on your documents
""")

# =========================
# SIDEBAR
# =========================
st.sidebar.header("📁 Upload Documents")

uploaded_file = st.sidebar.file_uploader(
    "Upload PDF or TXT file",
    type=["pdf", "txt"]
)

# =========================
# SESSION STATE (optional future use)
# =========================
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

# =========================
# MAIN PROCESS
# =========================
if uploaded_file:

    # Step 1: Save file locally
    os.makedirs("data", exist_ok=True)
    file_path = os.path.join("data", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("✅ File uploaded successfully!")

    # Step 2: Load document
    with st.spinner("📄 Reading document..."):
        documents = load_document(file_path)

    st.info(f"📄 Document loaded: {len(documents)} pages/sections")

    # Preview
    st.subheader("📖 Document Preview")
    st.text(documents[0].page_content[:1000])

    # Step 3: Split into chunks
    with st.spinner("✂️ Splitting document into chunks..."):
        chunks = split_documents(documents)

    st.success(f"✅ Total chunks created: {len(chunks)}")

    # Step 4: Create Vector DB
    with st.spinner("🧠 Creating AI memory (Embeddings + ChromaDB)..."):
        vectorstore = create_vectorstore(chunks)

    st.session_state.vectorstore = vectorstore

    st.success("🚀 Vector database created successfully!")

    st.markdown("---")
    st.subheader("📊 Processing Summary")

    st.write({
        "File Name": uploaded_file.name,
        "Pages/Sections": len(documents),
        "Chunks Created": len(chunks),
        "Status": "Ready for AI Q&A (Next Phase)"
    })

else:
    st.info("👈 Upload a PDF or TXT file to begin")

# =========================
# PLACEHOLDER FOR NEXT PHASE
# =========================
st.markdown("---")
st.subheader("🤖 Ask Questions ")

user_query = st.text_input("Ask something about your documents:")

if user_query:

    if st.session_state.vectorstore is None:
        st.error("Please upload a document first!")
    else:
        with st.spinner("🤖 Thinking..."):

            answer, docs = get_answer(user_query)

        st.subheader("🧠 AI Answer")
        st.write(answer)

        st.subheader("📚 Retrieved Context")

        for i, doc in enumerate(docs):
            st.markdown(f"**Chunk {i+1}:**")
            st.text(doc.page_content[:500])