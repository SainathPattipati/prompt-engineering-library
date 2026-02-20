"""Few-shot learning templates."""

from typing import List, Dict, Any


class FewShotTemplate:
    """Few-shot learning with examples."""
    
    def __init__(self, task: str, examples: List[Dict[str, str]] = None):
        self.task = task
        self.examples = examples or []
    
    def render(self, input_text: str) -> str:
        """Render few-shot prompt."""
        prompt = f"Task: {self.task}\n\n"
        
        for i, example in enumerate(self.examples):
            prompt += f"Example {i+1}:\n"
            prompt += f"Input: {example.get('input')}\n"
            prompt += f"Output: {example.get('output')}\n\n"
        
        prompt += f"Input: {input_text}\nOutput:"
        return prompt
