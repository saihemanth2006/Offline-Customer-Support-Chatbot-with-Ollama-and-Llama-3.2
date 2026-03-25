# Offline Customer Support Chatbot

An **offline, privacy-preserving** customer support chatbot for a fictional e-commerce store ("Chic Boutique"), built using [Ollama](https://ollama.com) and Meta's **Llama 3.2 (3B)** model.

All inference runs locally — no customer data is sent to any external server.

---

## Project Overview

This project evaluates the feasibility of using a local LLM for e-commerce customer support. It compares two prompt engineering strategies:

- **Zero-Shot Prompting** — The model is given a role and a query, with no examples.
- **One-Shot Prompting** — The model is given a role, one example interaction, and then the query.

20 customer queries were adapted from the [Ubuntu Dialogue Corpus](https://huggingface.co/datasets/rguo12/ubuntu_dialogue_corpus) and used to benchmark both approaches.

---

## File Structure

```
├── chatbot.py                  # Main script — runs all queries, writes results
├── report.md                   # Analysis report comparing prompting methods
├── setup.md                    # Step-by-step setup and run instructions
├── README.md                   # This file
├── prompts/
│   ├── zero_shot_template.txt  # Zero-shot prompt template
│   └── one_shot_template.txt   # One-shot prompt template (with example)
└── eval/
    └── results.md              # Full results table with manual scores
```

---

## Quick Start

See [setup.md](./setup.md) for detailed instructions. In brief:

```bash
# 1. Install Ollama and pull the model
ollama pull llama3.2:3b

# 2. Set up Python environment
python3 -m venv venv && source venv/bin/activate
pip install requests datasets

# 3. Run the chatbot
python chatbot.py
```

---

## Key Findings

| Criterion | Zero-Shot | One-Shot |
|-----------|:---------:|:--------:|
| Relevance | 4.70 / 5 | 4.85 / 5 |
| Coherence | 4.95 / 5 | 5.00 / 5 |
| Helpfulness | 4.30 / 5 | 4.85 / 5 |
| **Overall** | **4.65** | **4.90** |

One-shot prompting consistently outperformed zero-shot, especially in **helpfulness** (+0.55 average). See [report.md](./report.md) for the full analysis.

---

## Tech Stack

- **Runtime:** Python 3.9+
- **LLM Server:** [Ollama](https://ollama.com)
- **Model:** [Llama 3.2 3B](https://ollama.com/library/llama3.2) by Meta AI
- **Dataset:** [Ubuntu Dialogue Corpus v2.0](https://huggingface.co/datasets/rguo12/ubuntu_dialogue_corpus)
- **Libraries:** `requests`, `datasets`

---

## Privacy Rationale

Running LLMs locally ensures compliance with data privacy regulations (GDPR, CCPA, India's DPDP Act 2023). No customer queries or personal data leave the local machine during inference.
