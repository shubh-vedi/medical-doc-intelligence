import streamlit as st
import os
import shutil
from dotenv import load_dotenv
from ingestion import MedicalIngestor
from rag import MedicalRAG
from utils import base64_to_pil

# Load env variables
load_dotenv()

# Page Config
st.set_page_config(
    page_title="Medical Doc Intelligence 🩺",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

if "rag_system" not in st.session_state:
    st.session_state.rag_system = None

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    api_key = st.text_input("Google API Key", type="password")
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key
    
    st.markdown("---")
    st.header("📂 Upload Medical Records")
    uploaded_file = st.file_uploader("Upload File (PDF, X-Ray, Scan)", type=["pdf", "png", "jpg", "jpeg"])
    
    process_btn = st.button("Processing & Indexing", type="primary")

    if st.button("Clear History"):
        st.session_state.messages = []
        if st.session_state.rag_system:
            try:
                st.session_state.rag_system.clear_database()
            except:
                pass
        st.rerun()

# Main Logic
st.title("Medical Document Intelligence System 🩺")
st.markdown("ask questions about patient records, X-rays, and lab reports.")

# File Processing Logic
if uploaded_file and os.environ.get("GOOGLE_API_KEY"):
    if st.session_state.rag_system is None:
         if st.button("🚀 Process & Index Document", key="process_idx"):
            with st.spinner("Analyzing document... Reading text & Scanning images (X-rays/CT)..."):
                # Determine file type
                file_ext = uploaded_file.name.split(".")[-1].lower()
                temp_filename = f"temp.{file_ext}"
                
                # Save temp file
                with open(temp_filename, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Initialize Components
                ingestor = MedicalIngestor(os.environ["GOOGLE_API_KEY"])
                rag = MedicalRAG(os.environ["GOOGLE_API_KEY"])
                st.session_state.rag_system = rag
                
                # Ingest based on type
                if file_ext == "pdf":
                    documents = ingestor.extract_text_and_images(temp_filename)
                else:
                    # It's an image
                    documents = ingestor.process_image(temp_filename)
                    
                st.success(f"Extracted {len(documents)} chunks/images from report.")
                
                # Index
                rag.add_documents(documents)
                st.success("Indexing complete! You can now chat with the document.")

# Chat Interface
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a clinical question (e.g., 'What does the X-ray show?')..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if not st.session_state.rag_system:
        response = "Please upload a document and click 'Process & Index Document' first."
        with st.chat_message("assistant"):
            st.warning(response)
        st.session_state.messages.append({"role": "assistant", "content": response})
    else:
        # Assistant Response
        with st.chat_message("assistant"):
            with st.spinner("Consulting knowledge base..."):
                response, sources = st.session_state.rag_system.answer_query(prompt)
                
                st.markdown(response)
                
                # Show Evidence
                with st.expander("🔍 View Cited Evidence (Text & Images)"):
                    for i, doc in enumerate(sources):
                        st.markdown(f"**Source {i+1}** (Page {doc.metadata.get('page')})")
                        st.info(doc.page_content)
                        
                        # If image, render it
                        if doc.metadata.get("type") == "image":
                            base_image_data = doc.metadata.get("image_data")
                            if base_image_data:
                                try:
                                    img = base64_to_pil(base_image_data)
                                    st.image(img, caption="Retrieved Medical Image", use_column_width=True)
                                except Exception as e:
                                    st.error(f"Could not render image: {e}")
                
        st.session_state.messages.append({"role": "assistant", "content": response})
