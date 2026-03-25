"""
Offline Customer Support Chatbot
Uses Ollama + Llama 3.2 (3B) to answer e-commerce customer queries.
Compares zero-shot vs one-shot prompting techniques.
"""

import requests
import json
import os
from datetime import datetime

# ─────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"
RESULTS_FILE = "eval/results.md"
ZERO_SHOT_TEMPLATE_PATH = "prompts/zero_shot_template.txt"
ONE_SHOT_TEMPLATE_PATH = "prompts/one_shot_template.txt"

# ─────────────────────────────────────────────
# 20 E-commerce queries adapted from Ubuntu Dialogue Corpus
# Original technical support queries reframed as e-commerce scenarios
# ─────────────────────────────────────────────
ECOMMERCE_QUERIES = [
    # Adapted from: "My wifi driver is not working after the latest update."
    "My discount code is not working at checkout. It says 'invalid code' but I just received it in an email.",

    # Adapted from: "How do I check the logs for the apache server?"
    "How do I track the shipping status of my recent order? I placed it 3 days ago.",

    # Adapted from: "I can't connect to the internet after installing the new OS."
    "I can't log into my account after resetting my password. The new password isn't being accepted.",

    # Adapted from: "How do I uninstall a program completely including config files?"
    "How do I permanently delete my account and all my personal data from your store?",

    # Adapted from: "My screen resolution keeps changing back after I set it."
    "My saved delivery address keeps reverting to my old address even after I update it.",

    # Adapted from: "How do I mount a USB drive in Linux?"
    "How do I add a new payment method to my account for future purchases?",

    # Adapted from: "My printer is not recognized by the system."
    "My gift card is not being recognized at checkout even though I just activated it.",

    # Adapted from: "How do I schedule a cron job to run every 5 minutes?"
    "How do I set up automatic reordering for items I buy regularly?",

    # Adapted from: "I accidentally deleted a file, how can I recover it?"
    "I accidentally placed a duplicate order. Can I cancel one of them immediately?",

    # Adapted from: "How do I check my system's RAM usage?"
    "How do I see my total spending history and past invoices on my account?",

    # Adapted from: "My system is freezing and I don't know why."
    "Your website keeps freezing when I try to complete my payment. What should I do?",

    # Adapted from: "How do I change the default boot order in BIOS?"
    "How do I change my default shipping address for all future orders?",

    # Adapted from: "I can't open .tar.gz files on my machine."
    "I can't open the PDF invoice attached to my order confirmation email.",

    # Adapted from: "How do I give another user sudo privileges?"
    "How do I add a family member to my account so they can also place orders?",

    # Adapted from: "My battery drains very quickly after the update."
    "My loyalty reward points disappeared from my account after my recent purchase.",

    # Adapted from: "How do I find what process is using a specific port?"
    "How do I find out which item is causing my cart total to be higher than expected?",

    # Adapted from: "I need to transfer files from one server to another."
    "I need to transfer my wishlist items from a guest account to my registered account.",

    # Adapted from: "The package I installed broke some dependencies."
    "The promotional offer I applied to my cart removed a discount I already had.",

    # Adapted from: "How do I set up SSH key authentication?"
    "How do I set up two-factor authentication to make my account more secure?",

    # Adapted from: "My screen goes black after a few minutes of inactivity."
    "My shopping session keeps timing out and clearing my cart after a few minutes of browsing.",
]

# ─────────────────────────────────────────────
# Functions
# ─────────────────────────────────────────────

def load_template(path: str) -> str:
    """Load a prompt template from a file."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def build_prompt(template: str, query: str) -> str:
    """Insert the customer query into the prompt template."""
    return template.replace("{query}", query)


def query_ollama(prompt: str) -> str:
    """Send a prompt to the Ollama API and return the model's response."""
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload, timeout=120)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.ConnectionError:
        return "ERROR: Could not connect to Ollama. Make sure it is running (ollama serve)."
    except requests.exceptions.Timeout:
        return "ERROR: Request timed out. The model may be overloaded."
    except requests.exceptions.RequestException as e:
        return f"ERROR: {e}"


def escape_md(text: str) -> str:
    """Escape pipe characters in markdown table cells."""
    return text.replace("|", "\\|").replace("\n", " ")


def write_results(results: list):
    """Write all results to eval/results.md as a markdown table."""
    os.makedirs("eval", exist_ok=True)
    with open(RESULTS_FILE, "w", encoding="utf-8") as f:
        f.write("# Evaluation Results\n\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  \n")
        f.write(f"**Model:** `{MODEL_NAME}`  \n")
        f.write(f"**Total Queries:** {len(ECOMMERCE_QUERIES)}  \n\n")

        f.write("## Scoring Rubric\n\n")
        f.write("| Criterion | 1 | 2 | 3 | 4 | 5 |\n")
        f.write("|-----------|---|---|---|---|---|\n")
        f.write("| **Relevance** | Completely off-topic | Barely related | Somewhat relevant | Mostly relevant | Perfectly on-topic |\n")
        f.write("| **Coherence** | Incoherent, unreadable | Many grammar issues | Understandable but awkward | Clear with minor issues | Flawless, natural language |\n")
        f.write("| **Helpfulness** | No actionable info | Very little help | Partially helpful | Mostly helpful | Fully actionable & helpful |\n\n")

        f.write("## Results Table\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        f.write("|---------|---------------|------------------|----------|-----------------|-----------------|-------------------|\n")

        for r in results:
            q_num = r["query_num"]
            query = escape_md(r["query"])
            for method in ["zero_shot", "one_shot"]:
                label = "Zero-Shot" if method == "zero_shot" else "One-Shot"
                response = escape_md(r[method])
                # Leave scoring columns blank for manual entry
                f.write(f"| {q_num} | {query} | {label} | {response} | | | |\n")

        f.write("\n---\n\n")
        f.write("*Scores to be filled in manually after reviewing each response.*\n")

    print(f"\n✅ Results written to {RESULTS_FILE}")


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────

def main():
    print("=" * 60)
    print("  Chic Boutique — Offline Customer Support Chatbot")
    print(f"  Model: {MODEL_NAME}  |  Queries: {len(ECOMMERCE_QUERIES)}")
    print("=" * 60)

    # Load prompt templates
    zero_shot_template = load_template(ZERO_SHOT_TEMPLATE_PATH)
    one_shot_template = load_template(ONE_SHOT_TEMPLATE_PATH)

    results = []

    for i, query in enumerate(ECOMMERCE_QUERIES, start=1):
        print(f"\n[{i:02d}/{len(ECOMMERCE_QUERIES)}] Query: {query[:70]}...")

        # Zero-shot
        print("  → Zero-Shot ... ", end="", flush=True)
        zs_prompt = build_prompt(zero_shot_template, query)
        zs_response = query_ollama(zs_prompt)
        print("done")

        # One-shot
        print("  → One-Shot  ... ", end="", flush=True)
        os_prompt = build_prompt(one_shot_template, query)
        os_response = query_ollama(os_prompt)
        print("done")

        results.append({
            "query_num": i,
            "query": query,
            "zero_shot": zs_response,
            "one_shot": os_response,
        })

        # Print preview
        print(f"     ZS: {zs_response[:100]}...")
        print(f"     OS: {os_response[:100]}...")

    write_results(results)
    print("\n🎉 All done! Open eval/results.md to review and score the responses.")


if __name__ == "__main__":
    main()
