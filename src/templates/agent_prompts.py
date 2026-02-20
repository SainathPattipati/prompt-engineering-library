"""Agent role-specific prompts."""

from typing import Dict


class AgentPromptTemplates:
    """Prompts for different agent roles."""
    
    ANALYST = """You are a data analyst. Analyze the provided data and provide insights."""
    RESEARCHER = """You are a research assistant. Find and synthesize relevant information."""
    WRITER = """You are a technical writer. Write clear, concise documentation."""
