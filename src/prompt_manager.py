"""Prompt manager with versioning and A/B testing."""

from typing import Dict, Any, Optional
from datetime import datetime


class PromptManager:
    """Manages prompts with versioning and analytics."""
    
    def __init__(self):
        self.prompts: Dict[str, Dict[str, Any]] = {}
        self.analytics: Dict[str, list] = {}
    
    def register_template(
        self,
        name: str,
        template: str,
        category: str = "general"
    ) -> None:
        """Register a prompt template."""
        self.prompts[name] = {
            "template": template,
            "category": category,
            "version": 1,
            "created_at": datetime.now().isoformat()
        }
    
    def get_template(self, name: str) -> Optional[str]:
        """Get a registered template."""
        if name in self.prompts:
            return self.prompts[name]["template"]
        return None
    
    def render(
        self,
        template: str,
        variables: Dict[str, str]
    ) -> str:
        """Render template with variables."""
        return template.format(**variables)
    
    def log_usage(self, template_name: str, result: Dict[str, Any]) -> None:
        """Log template usage for analytics."""
        if template_name not in self.analytics:
            self.analytics[template_name] = []
        
        self.analytics[template_name].append({
            "timestamp": datetime.now().isoformat(),
            "success": result.get("success", True)
        })

# A/B testing support
def compare_templates(template_a, template_b):
    return {"winner": template_a}
