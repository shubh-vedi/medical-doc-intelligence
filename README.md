# 🩺 Medical Document Intelligence System

A **Multimodal RAG (Retrieval-Augmented Generation)** application designed for healthcare professionals. This system ingests medical records (PDFs) and medical images (X-rays, CT scans), uses **Google Gemini Vision** to understand them, and allows doctors to ask clinical questions and get evidence-backed answers.

## 🌟 Features

*   **Multimodal Ingestion**: Upload **PDFs** (text + embedded images) or **Standalone Images** (JPG, PNG, X-rays).
*   **AI Vision Analysis**: Uses **Gemini 2.5 Pro** to generate detailed clinical descriptions of medical images (X-rays, charts, scans).
*   **RAG Retrieval**: semantic search across both text records and image descriptions.
*   **Evidence Citation**: Answers include citations to specific pages and display the retrieved images directly in the chat.
*   **Privacy-First Design**: Processes files locally in memory (no permanent storage of patient data on disk).

## 🛠️ Tech Stack

*   **LLM & Vision**: Google Gemini 2.5 Pro
*   **Embeddings**: Google Generative AI Embeddings (`gemini-embedding-001`)
*   **Orchestration**: LangChain
*   **Vector Store**: ChromaDB (Local)
*   **UI**: Streamlit
*   **PDF Parsing**: PyMuPDF

## 🚀 Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd medical-doc-intelligence
    ```

2.  **Create a virtual environment** (optional but recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up Environment**:
    *   You need a **Google API Key** (get one at [aistudio.google.com](https://aistudio.google.com/)).
    *   You can set it in a `.env` file or enter it in the app sidebar.

## 🏃‍♂️ Usage

1.  **Run the App**:
    ```bash
    streamlit run app.py
    ```

2.  **Configure**:
    *   Enter your `GOOGLE_API_KEY` in the sidebar.

3.  **Upload Data**:
    *   **PDFs**: Upload full patient reports. The app will extract text and "read" any embedded images.
    *   **Images**: Upload X-rays or Scans directly (JPG/PNG).

4.  **Chat**:
    *   Click **"Processing & Indexing"**.
    *   Ask questions like:
        *   *"What does the chest X-ray show?"*
        *   *"Are there any signs of pneumonia?"*
        *   *"Summarize the patient's lab results."*

## 📂 Sample Data for Testing

Since real patient data is private, we have provided tools to help you test:

*   **`DATA_SOURCES.md`**: Links to open-source datasets (MTSamples, NIH X-Rays).
*   **Synthetic Generator**: Run `python generate_sample_data.py` to generate a realistic mock patient PDF with charts.

## ⚠️ Disclaimer
This tool is for **demonstration and research purposes only**. It is not a medical device and should not be used for clinical diagnosis or treatment decisions.
