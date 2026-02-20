# Prompt Engineering Library

**Production-tested prompt templates for enterprise AI**

Library of 30+ battle-tested prompt templates across 8 categories for Fortune 500 deployments.

## Categories

1. **Chain of Thought**: Reasoning task templates
2. **Few-Shot Learning**: Example-based prompting
3. **RAG Prompts**: System and user prompts for retrieval
4. **Agent Prompts**: Role-specific agent prompts
5. **Extraction**: Structured data extraction
6. **Analysis**: Data analysis templates
7. **Writing**: Content generation
8. **Translation**: Multi-language templates

## Quick Start

```python
from templates import ChainOfThoughtTemplate, PromptManager

pm = PromptManager()
prompt = pm.get_template("reasoning_math")
result = pm.render(prompt, variables={"problem": "..."})
```

## Features

- 30+ production-ready templates
- Version control and A/B testing
- Performance analytics
- Easy customization
- Enterprise support

## License

MIT
