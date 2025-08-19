import re
import os
from typing import List, Dict, Any, Optional
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
from langchain.schema import Document
from django.conf import settings
from dotenv import load_dotenv
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

class DocumentProcessor:
    def __init__(self):
        """Initialize the document processor with configuration from settings."""
        try:
            self.documents_dir = getattr(settings, "DOCUMENTS_DIR", "D:/messa/Documents/foot")
            self.persist_directory = getattr(settings, "PERSIST_DIRECTORY", "MyVectorDB1.0")
            self.groq_api_key = os.getenv("GROQ_API_KEY")
            
            if not self.groq_api_key:
                raise ValueError("GROQ_API_KEY environment variable not set")
                
            self.embedding_function = None
            self.vectorstore = None
            self.qa_chain = None
            self.memory = None
            
            self.initialize_components()
            
        except Exception as e:
            logger.error(f"Failed to initialize DocumentProcessor: {str(e)}")
            raise

    def initialize_components(self):
        """Initialize all components in the correct order."""
        self.initialize_embeddings()
        self.initialize_vectorstore()
        self.initialize_memory()
        self.initialize_llm()
        self.initialize_qa_chain()

    def initialize_embeddings(self):
        """Initialize the HuggingFace embeddings model."""
        self.embedding_function = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={'device': 'cpu'}
        )

    def load_and_process_documents(self) -> List[Dict[str, Any]]:
        """Load and process documents from the configured directory."""
        try:
            loader = DirectoryLoader(
                self.documents_dir,
                glob="**/*.pdf",
                loader_cls=PyPDFLoader,
                show_progress=True,
                use_multithreading=True
            )
            pages = loader.load()
            
            return [self.process_page(page) for page in pages]
            
        except Exception as e:
            logger.error(f"Error loading documents: {str(e)}")
            raise

    def process_page(self, page) -> Dict[str, Any]:
        """Process a single document page."""
        cleaned_text = re.sub(r'\s+', ' ', page.page_content).strip()
        return {
            "text": cleaned_text,
            "metadata": {
                "source": page.metadata['source'],
                "title": os.path.basename(page.metadata['source']),
                "page": page.metadata.get('page', 1)
            }
        }

    def initialize_vectorstore(self):
        """Initialize or load the vector store."""
        try:
            all_docs = self.load_and_process_documents()
            
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=50,
                length_function=len,
                add_start_index=True
            )
            
            docs = [
                (chunk, doc["metadata"]) 
                for doc in all_docs 
                for chunk in text_splitter.split_text(doc["text"])
            ]
            
            final_docs = [
                Document(
                    page_content=chunk,
                    metadata={
                        **metadata,
                        "chunk_id": f"{metadata['source']}-{i}-{metadata['page']}"
                    }
                ) 
                for i, (chunk, metadata) in enumerate(docs)
            ]

            self.vectorstore = Chroma.from_documents(
                documents=final_docs,
                embedding=self.embedding_function,
                persist_directory=self.persist_directory
            )
            
        except Exception as e:
            logger.error(f"Error initializing vectorstore: {str(e)}")
            raise

    def initialize_memory(self):
        """Initialize conversation memory."""
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            input_key="question"
        )

    def initialize_llm(self):
        """Initialize the Groq LLM."""
        self.groq_llm = ChatGroq(
            model_name="llama-3.3-70b-versatile",
            api_key=self.groq_api_key,
            temperature=0.7
        )

    def initialize_qa_chain(self):
        """Initialize the QA chain with proper configuration."""
        try:
            template = """  
Tu es un spécialiste du football africain. 
Analyse la question et réponds de manière appropriée :

- Pour les salutations simples : réponds courtoisement
- Pour les questions générales : fournis une vue d'ensemble
- Pour les questions spécifiques : sois précis avec des sources

Question: {question}

Contexte disponible: {context}

Historique: {chat_history}

Réponse:
"""
            
            prompt = PromptTemplate(
                input_variables=["question", "context", "chat_history"],
                template=template
            )
            
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=self.groq_llm,
                chain_type="stuff",
                retriever=self.vectorstore.as_retriever(search_kwargs={"k": 5}),
                return_source_documents=True,
                chain_type_kwargs={
                    "prompt": prompt,
                    "memory": self.memory,
                    "document_variable_name": "context"
                }
            )
            
        except Exception as e:
            logger.error(f"Error initializing QA chain: {str(e)}")
            raise

    def get_answer(self, question: str) -> Dict[str, Any]:
        """Get an answer to a question using the QA chain."""
        try:
            if not question or not isinstance(question, str):
                raise ValueError("Question must be a non-empty string")
                
            response = self.qa_chain({"query": question})
            
            sources = []
            seen_sources = set()
            
            for doc in response.get('source_documents', []):
                source_id = f"{doc.metadata['source']}-{doc.metadata['page']}"
                if source_id not in seen_sources:
                    seen_sources.add(source_id)
                    sources.append({
                        "source": doc.metadata.get("source", "Inconnu"),
                        "title": doc.metadata.get("title", "Document"),
                        "page": doc.metadata.get("page", "N/A")
                    })

            return {
                "response": response.get('result', 'No answer found'),
                "sources": sources
            }
            
        except Exception as e:
            logger.error(f"Error getting answer: {str(e)}")
            return {
                "response": "Sorry, an error occurred while processing your question",
                "sources": []
            }