"""Chain of thought prompt templates."""

from typing import Dict, Any


class ChainOfThoughtTemplate:
    """CoT templates for reasoning tasks."""
    
    @staticmethod
    def math_reasoning() -> str:
        return """Think step by step. Show your work.
        
Problem: {problem}

Solution:"""
    
    @staticmethod
    def logic_inference() -> str:
        return """Use logical reasoning to solve this.
        
Question: {question}

Answer:"""

# Additional reasoning templates
def scientific_reasoning():
    return "Apply scientific method step by step."
