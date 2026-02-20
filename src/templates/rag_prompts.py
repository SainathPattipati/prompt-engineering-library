"""RAG system and user prompts."""

from typing import List


class RAGPromptTemplates:
    """Templates for RAG systems."""
    
    @staticmethod
    def system_prompt() -> str:
        return """You are a helpful assistant with access to relevant documents.
        
Use the provided context to answer questions accurately.
If information is not in the context, say so."""
    
    @staticmethod
    def user_prompt_template() -> str:
        return """Context: {context}

Question: {question}

Answer:"""
