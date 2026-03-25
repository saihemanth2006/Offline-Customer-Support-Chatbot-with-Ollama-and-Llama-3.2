# Setup Guide — Offline Customer Support Chatbot

This guide walks you through setting up and running the Chic Boutique offline customer support chatbot using Ollama and Llama 3.2 on your local machine.

---

## Prerequisites

- **OS:** macOS, Windows 10/11, or Linux (Ubuntu 20.04+)
- **RAM:** Minimum 8 GB (16 GB recommended)
- **Disk Space:** ~3 GB free (for the Llama 3.2 model)
- **Python:** 3.9 or later
- **Internet:** Required only for initial setup (model download and pip installs)

---

## Step 1: Install Ollama

### macOS / Windows
1. Visit [https://ollama.com](https://ollama.com)
2. Download the installer for your OS
3. Run the installer and follow the on-screen instructions
4. Ollama will appear in your menu bar (macOS) or system tray (Windows)

### Linux
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Verify Installation
```bash
ollama --version
```
You should see output like `ollama version 0.x.x`.

---

## Step 2: Pull the Llama 3.2 Model

This downloads approximately 2 GB — ensure you have a stable internet connection.

```bash
ollama pull llama3.2:3b
```

### Optional: Test the Model Interactively
```bash
ollama run llama3.2:3b
# Type a message and press Enter. Type /bye to exit.
```

---

## Step 3: Clone or Download the Project

```bash
git clone <your-repository-url>
cd offline-customer-support-chatbot
```

Confirm the structure looks like this:

```
offline-customer-support-chatbot/
├── chatbot.py
├── report.md
├── setup.md
├── README.md
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
└── eval/
    └── results.md
```

---

## Step 4: Set Up the Python Environment

```bash
# Create a virtual environment
python3 -m venv venv

# Activate it
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install required libraries
pip install requests datasets
```

---

## Step 5: Start the Ollama Server

Ollama typically starts automatically on macOS and Windows after installation.

If it isn't running, start it manually:

```bash
# macOS/Linux
ollama serve

# Linux (as a background service)
systemctl --user start ollama
```

Verify the server is running by visiting [http://localhost:11434](http://localhost:11434) in your browser. You should see: `Ollama is running`.

---

## Step 6: Run the Chatbot

```bash
python chatbot.py
```

The script will:
1. Load both prompt templates from `prompts/`
2. Iterate through all 20 e-commerce queries
3. Generate a zero-shot and one-shot response for each query
4. Write all results to `eval/results.md`

**Expected runtime:** 5–20 minutes depending on your hardware (CPU-only is slower).

---

## Step 7: Review and Score Results

After the script finishes, open `eval/results.md` in any Markdown viewer (VS Code, GitHub, Typora) and manually fill in the score columns for each response.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `Connection refused` error | Make sure Ollama is running. Run `ollama serve` in a terminal. |
| Slow responses (30+ seconds) | Normal on CPU-only machines. Reduce queries for a quick test. |
| `Model not found` error | Run `ollama pull llama3.2:3b` again. |
| `ModuleNotFoundError` | Activate your virtual environment and run `pip install requests datasets`. |
| High memory usage | Close other applications. The model needs ~4 GB of RAM. |

---

## Optional: Use a Different Model

To experiment with another model, pull it first:

```bash
ollama pull mistral:7b
# or
ollama pull phi3:mini
```

Then update the `MODEL_NAME` constant at the top of `chatbot.py`:

```python
MODEL_NAME = "mistral:7b"
```
