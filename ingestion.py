import os
import fitz  # PyMuPDF
import io
from PIL import Image
from langchain_core.documents import Document
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from utils import pil_to_base64

class MedicalIngestor:
    def __init__(self, api_key):
        self.vision_model = ChatGoogleGenerativeAI(
            model="gemini-2.5-pro",
            google_api_key=api_key,
            temperature=0.2
        )

    def extract_text_and_images(self, pdf_path):
        """Extracts text and images from a PDF."""
        doc = fitz.open(pdf_path)
        text_docs = []
        image_docs = []
        
        for i, page in enumerate(doc):
            # 1. Text Extraction
            text = page.get_text()
            if text.strip():
                text_docs.append(Document(
                    page_content=text,
                    metadata={"source": pdf_path, "page": i + 1, "type": "text"}
                ))
            
            # 2. Image Extraction
            image_list = page.get_images(full=True)
            for img_index, img in enumerate(image_list):
                xref = img[0]
                base_image = doc.extract_image(xref)
                image_bytes = base_image["image"]
                
                # Filter small icons/logos
                if len(image_bytes) < 5000: # 5KB threshold
                    continue
                    
                image = Image.open(io.BytesIO(image_bytes))
                
                # Generate Description
                description = self._analyze_image(image)
                
                image_docs.append(Document(
                    page_content=f"IMAGE DESCRIPTION ON PAGE {i+1}: {description}",
                    metadata={
                        "source": pdf_path,
                        "page": i + 1,
                        "type": "image",
                        "image_data": pil_to_base64(image) # Storing base64 for retrieval display
                    }
                ))
                
        return text_docs + image_docs

    def process_image(self, image_path):
        """Process a standalone image file (JPG/PNG)."""
        image = Image.open(image_path)
        description = self._analyze_image(image)
        
        return [Document(
            page_content=f"UPLOADED IMAGE DESCRIPTION: {description}",
            metadata={
                "source": image_path,
                "page": 1,
                "type": "image",
                "image_data": pil_to_base64(image)
            }
        )]

    def _analyze_image(self, image):
        """Uses Gemini Vision to generate a detailed medical description."""
        b64_image = pil_to_base64(image)
        
        message = HumanMessage(
            content=[
                {
                    "type": "text", 
                    "text": "Analyze this medical image in detail. If it is an X-ray, CT scan, or graph, describe the findings, key anomalies, and any visible text. If it is a generic document header, just say 'Header'."
                },
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/png;base64,{b64_image}"}
                }
            ]
        )
        
        try:
            response = self.vision_model.invoke([message])
            return response.content
        except Exception as e:
            return f"Error analyzing image: {e}"
