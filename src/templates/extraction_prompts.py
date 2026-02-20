"""Structured data extraction templates."""

from typing import Dict, Any


class ExtractionTemplate:
    """Templates for structured extraction."""
    
    @staticmethod
    def json_extraction() -> str:
        return """Extract information as JSON.

Text: {text}

Expected schema: {schema}

JSON:"""
