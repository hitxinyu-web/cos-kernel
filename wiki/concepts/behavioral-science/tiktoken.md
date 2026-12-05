---
title: "Tiktoken"
type: "concept"
tier: "L1"
tags:
  - tokenizer-library
  - optimization
  - behavioral-science
origin: "ingest | raw/clippings/2026/07/18/what-are-tokens-and-how-to-count-them.md"
---

# Tiktoken

> [!NOTE]
> **Tiktoken** is an open-source, high-performance Byte Pair Encoding (BPE) tokenizer library developed by OpenAI. Written in Rust with Python bindings, it is engineered for maximum speed and serves as the standard tool for programmatically encoding and decoding text for OpenAI's language models.

## 🚀 Performance & Architecture

*   **Rust Core**: By implementing the core BPE merge logic in Rust, Tiktoken achieves execution speeds up to 3x-6x faster than alternative Python-based subword tokenizers.
*   **Thread Safety**: Supports concurrent, multi-threaded tokenization for handling large datasets in training and evaluation pipelines.

## 📁 Standard OpenAI Encodings

Tiktoken supports several standard BPE encodings, corresponding to different model families:

| Encoding Name | Vocabulary Size | Models Supported | Key Characteristics |
| --- | --- | --- | --- |
| **`r50k_base`** | $\approx$ 50,000 | Davinci, GPT-3 | Standard base BPE encoding for early LLMs. |
| **`p50k_base`** | $\approx$ 50,000 | Codex | Optimized for source code token patterns. |
| **`cl100k_base`** | $\approx$ 100,000 | GPT-3.5-Turbo, GPT-4 | Highly compressed vocabulary, improving Chinese and code representation. |
| **`o200k_base`** | $\approx$ 200,000 | GPT-4o, GPT-4o-mini | Expanded multilingual vocabulary, lowering token counts for non-English texts. |

## 💻 Programmatic Usage (Python)

Calculating token counts programmatically is essential for keeping requests within context bounds:
```python
import tiktoken

def count_tokens(text: str, model_name: str = "gpt-4") -> int:
    # Resolve the appropriate encoding schema for the target model
    encoding = tiktoken.encoding_for_model(model_name)
    # Encode text into token IDs and calculate length
    token_ids = encoding.encode(text)
    return len(token_ids)

# Example execution
prompt = "Lost in the middle context bottlenecks."
print(f"Token count: {count_tokens(prompt, 'gpt-4')}")
```

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [tokens](tokens.md) | [tokenization](tokenization.md) | [transformer-architecture](transformer-architecture.md)
> - **Entities**: [openai](../../entities/projects/openai.md) | [andrej-karpathy](../../entities/people/andrej-karpathy.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [what-are-tokens-and-how-to-count-them](../../summaries/behavioral-science/what-are-tokens-and-how-to-count-them.md)