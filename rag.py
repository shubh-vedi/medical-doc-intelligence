from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

class MedicalRAG:
    def __init__(self, api_key, persist_dir="./chroma_db"):
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="gemini-embedding-001",
            google_api_key=api_key
        )
        self.vectorstore = Chroma(
            persist_directory=persist_dir,
            embedding_function=self.embeddings,
            collection_name="medical_docs"
        )
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-pro",
            google_api_key=api_key,
            temperature=0.3
        )
        self.retriever = self.vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 4}
        )

    def add_documents(self, documents):
        """Adds text and image description documents to the vector store."""
        if documents:
            self.vectorstore.add_documents(documents)

    def answer_query(self, query):
        """Answers a query using RAG."""
        
        template = """You are an expert AI medical assistant. Use the provided context to answer the doctor's question.
        The context includes text from medical records and descriptions of images (X-rays, scans) extracted by an AI vision model.
        
        Context:
        {context}
        
        Question: {question}
        
        Answer professionally and cite the source page number if available. If the answer is not in the context, say so.
        """
        
        prompt = ChatPromptTemplate.from_template(template)
        
        chain = (
            {"context": self.retriever | self._format_docs, "question": RunnablePassthrough()}
            | prompt
            | self.llm
            | StrOutputParser()
        )
        
        # Retrieve context separately to return it for UI display
        source_docs = self.retriever.invoke(query)
        response = chain.invoke(query)
        
        return response, source_docs

    def _format_docs(self, docs):
        """Formats retrieved documents for the prompt."""
        formatted_content = []
        for doc in docs:
            content = doc.page_content
            source = f"(Page {doc.metadata.get('page')}, Type: {doc.metadata.get('type')})"
            formatted_content.append(f"{content} {source}")
        return "\n\n".join(formatted_content)

    def clear_database(self):
        """Clears the existing vector store."""
        self.vectorstore.delete_collection()
