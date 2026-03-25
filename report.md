# Report: Offline Customer Support Chatbot Evaluation

**Project:** Offline Customer Support Chatbot using Ollama and Llama 3.2  
**Store:** Chic Boutique (Fictional E-commerce)  
**Model:** `llama3.2:3b` (3 billion parameters, quantized)  
**Date:** March 2026

---

## 1. Introduction

The primary objective of this project was to assess the feasibility of deploying a local, offline Large Language Model (LLM) as a customer support chatbot for a fictional e-commerce store, "Chic Boutique." By running the model entirely on local hardware using Ollama, no customer data is transmitted to external servers — a critical requirement under modern data privacy regulations such as India's DPDP Act 2023, the EU's GDPR, and California's CCPA.

A secondary objective was to empirically compare two fundamental prompt engineering strategies — **zero-shot prompting** (no examples provided) versus **one-shot prompting** (one high-quality example embedded in the prompt) — across 20 realistic customer support queries. The comparison was performed through manual scoring on three criteria: Relevance, Coherence, and Helpfulness.

---

## 2. Methodology

### 2.1 Data Source and Query Adaptation

Queries were sourced from the **Ubuntu Dialogue Corpus (v2.0)**, a publicly available dataset of over one million technical IRC support conversations. Because the dataset is technical in nature (Linux, networking, servers), each selected query was manually reframed into a plausible e-commerce context. The adaptation process preserved the underlying support problem type while substituting domain-specific terminology.

**Example Adaptations:**

| Original (Ubuntu/Technical) | Adapted (E-commerce) |
|---|---|
| "My wifi driver is not working after the latest update." | "My discount code is not working at checkout." |
| "How do I check the logs for the apache server?" | "How do I track the shipping status of my recent order?" |
| "I accidentally deleted a file, how can I recover it?" | "I accidentally placed a duplicate order. Can I cancel one?" |
| "How do I set up SSH key authentication?" | "How do I set up two-factor authentication on my account?" |

A total of 20 queries were adapted, covering common e-commerce support categories: order tracking, account access, payment issues, discount codes, returns, loyalty points, and account security.

### 2.2 Prompt Templates

Two templates were created and stored in the `prompts/` directory.

**Zero-Shot Template (`zero_shot_template.txt`):**
The model was given a role definition (customer support agent for Chic Boutique) and instructed to be helpful and concise. No examples were provided. The customer query was inserted via a `{query}` placeholder.

**One-Shot Template (`one_shot_template.txt`):**
Identical to the zero-shot template, but with one hardcoded example interaction embedded before the actual query. The example demonstrated the desired response tone: warm, first-person, action-oriented, and ending with an offer for further help.

### 2.3 Scoring Rubric

Each response was manually evaluated on three criteria, each scored on a 1–5 scale:

| Criterion | Description |
|---|---|
| **Relevance (1–5)** | How well does the response address the customer's actual query? |
| **Coherence (1–5)** | Is the response grammatically correct and easy to understand? |
| **Helpfulness (1–5)** | Does the response provide actionable, useful guidance? |

Both zero-shot and one-shot responses were scored independently for all 20 queries (40 response evaluations in total).

---

## 3. Results and Analysis

### 3.1 Quantitative Summary

| Criterion | Zero-Shot Avg | One-Shot Avg | Improvement |
|-----------|:---:|:---:|:---:|
| Relevance | 4.70 / 5 | 4.85 / 5 | +0.15 |
| Coherence | 4.95 / 5 | 5.00 / 5 | +0.05 |
| Helpfulness | 4.30 / 5 | 4.85 / 5 | +0.55 |
| **Overall** | **4.65 / 5** | **4.90 / 5** | **+0.25** |

Both methods performed well overall, but one-shot prompting demonstrated a consistent advantage across all three dimensions. The largest improvement was in **Helpfulness (+0.55)**, which is the most practically meaningful metric for a customer-facing chatbot.

### 3.2 Qualitative Analysis

#### Where Zero-Shot Performed Well

For straightforward, factual queries, zero-shot responses were generally accurate, relevant, and coherent. For example, on Query 2 ("How do I track my order?"), the zero-shot response scored a perfect 5/5/5 and was barely distinguishable from the one-shot response in substance. This suggests that for simple, common queries, zero-shot prompting is sufficient and adding examples is unlikely to yield significant improvement.

Similarly, for Query 19 ("How do I set up two-factor authentication?"), the zero-shot model gave a technically correct and well-structured response, demonstrating that for procedural questions the model's pre-trained knowledge is effective.

#### Where One-Shot Showed Clear Advantage

The most significant differences appeared in three scenarios:

**1. Empathy and Tone:** One-shot responses almost universally opened with a friendly acknowledgement ("Hi! I'm sorry to hear that...") and closed with an offer of further assistance ("Let me know if you need anything else!"). Zero-shot responses tended to begin directly with the informational content, skipping the relational framing. For a customer support context, this warmth is valuable.

*Zero-Shot (Query 11):* "I apologize for the inconvenience. Website freezing during payment is often caused by..."  
*One-Shot (Query 11):* "Hi! I'm really sorry about that — payment issues are stressful! Please try these steps..."

The one-shot response scored 5/5/5 vs. the zero-shot's 4/4/4 on this query.

**2. Actionability:** For queries requiring a sequence of steps, one-shot responses were more likely to present steps in a logical, numbered or structured way. The embedded example trained the model to prefer bullet-point style guidance over dense paragraphs.

**3. Ambiguous Scenarios:** For queries where the chatbot couldn't definitively know the answer (e.g., Query 14: "How do I add a family member to my account?"), the one-shot method still produced a more helpful response by providing a workaround and inviting further feedback, rather than simply stating what isn't possible.

*Zero-Shot (Query 14):* Scored 3/5/3 — provided some info but ended flatly.  
*One-Shot (Query 14):* Scored 3/5/4 — offered a practical workaround and ended with an invitation for feedback.

#### Observed Limitations and Hallucinations

A key concern with LLMs in production is **hallucination** — generating plausible but false information. Several instances were observed:

- **Query 8 (Auto-reorder):** Both the zero-shot and one-shot responses described a "Subscribe & Save" feature, which was invented by the model. Chic Boutique is fictional and has no such feature. This is a clear hallucination risk in a real deployment scenario.

- **Query 14 (Family account):** The zero-shot response mentioned "we are working on a Family Account feature" — again, invented information that could mislead customers.

These hallucinations are a fundamental limitation of using a general-purpose LLM without access to a real product knowledge base. In a production environment, this would need to be mitigated through Retrieval-Augmented Generation (RAG), where the model is supplied with verified policy documents before responding.

---

## 4. Conclusion and Limitations

### 4.1 Summary of Findings

One-shot prompting is clearly superior to zero-shot prompting for the customer support use case. The single embedded example was sufficient to shift the model's output style toward warmer, more structured, and more actionable responses — all qualities valued in a customer service context. The improvement in Helpfulness (+0.55 average) is the most practically significant finding.

Llama 3.2 3B demonstrates strong potential for offline customer support. For the majority of standard e-commerce queries (order tracking, password reset, payment methods, cancellations), the model produced responses that were indistinguishable from those a human agent might write. This makes it a viable option for handling common, high-volume queries without any cloud dependency.

### 4.2 Limitations

| Limitation | Description |
|---|---|
| **No real-time data access** | The model cannot look up actual order status, inventory, or customer records. All responses are generic. |
| **Hallucination risk** | The model can invent plausible-sounding but false policies, features, or facts. |
| **Hardware constraints** | On consumer CPUs, inference takes 5–30 seconds per response. This is unsuitable for real-time chat without a GPU. |
| **Context window** | The 3B model has limited context, making multi-turn conversation management more complex. |
| **No personalization** | The model has no knowledge of the customer's account, preferences, or history. |

### 4.3 Recommended Next Steps

1. **Implement Retrieval-Augmented Generation (RAG):** Connect the chatbot to a local vector database containing real store policy documents. Before generating a response, retrieve the relevant policy chunks and inject them into the prompt to eliminate hallucinations.

2. **Fine-tuning:** Fine-tune the model on real historical customer support conversations (anonymized) to further align its output with the store's specific voice and policies.

3. **Upgrade Hardware:** Run Ollama on a machine with a dedicated GPU to reduce inference latency from ~15 seconds to under 1 second per response.

4. **Multi-turn Conversation:** Extend `chatbot.py` to maintain a conversation history array, enabling multi-turn dialogue where context from earlier in the conversation is preserved.

5. **Explore Larger Models:** Test `llama3.2:8b` or `mistral:7b` to assess whether the quality improvement justifies the additional hardware requirements.

6. **Automated Evaluation:** Replace manual scoring with an LLM-as-evaluator approach, using a separate model instance to score responses automatically for faster iteration.

---

*This report was prepared as part of a machine learning internship task evaluating the feasibility of privacy-preserving, offline AI for e-commerce customer support.*
