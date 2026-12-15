# GuardDesk

**A secure AI customer support system with LLM guardrails.**

GuardDesk screens every incoming support ticket before any AI model acts on it. Tickets are checked for prompt-injection attacks, classified by category and priority, answered with replies grounded in a company FAQ, and released to the customer only after a human agent approves them.

The system is company-agnostic: the FAQ and settings are configuration, so the same pipeline can be used for any business. The demo uses a fictional e-commerce company, *ShopEasy*.

---

## How it works

```
Ticket (text / voice)
   │
   ▼
Security check ──► blocked if it is a prompt-injection attempt
   │
   ▼
Category + priority
   │
   ▼
FAQ retrieval + AI draft reply
   │
   ▼
Hallucination check ──► PII masking
   │
   ▼
Human agent approval ──► reply sent
```

1. **Ticket submission:** the customer submits a complaint as text or voice.
2. **Security check:** a fine-tuned classifier detects prompt-injection and jailbreak attempts. Malicious tickets are blocked and logged.
3. **Category and priority:** safe tickets are classified into one of 11 support categories and assigned a priority.
4. **FAQ retrieval and draft reply:** relevant FAQ entries are retrieved and an LLM drafts a reply based only on that content.
5. **Hallucination check:** the draft is compared against the retrieved FAQ text to flag unsupported claims.
6. **PII masking:** personal details such as phone numbers, emails and card numbers are masked.
7. **Agent approval:** a support agent reviews, edits, approves or rejects the reply before it reaches the customer.

## Components

| Component | Approach |
|---|---|
| Prompt-injection detector | Fine-tuned DistilBERT (`distilbert-base-uncased`), binary classifier |
| Ticket category classifier | TF-IDF + Logistic Regression, 11 categories |
| Priority | Rule-based (keywords and category) |
| Reply generation | Retrieval-augmented generation: sentence-transformers + FAISS over the FAQ, LLM via Groq API |
| Hallucination check | Natural language inference model comparing the reply with the retrieved FAQ text |
| PII masking | Microsoft Presidio with custom recognizers for Indian phone numbers |
| Voice tickets | Speech-to-text, then the same pipeline as text tickets |
| Interface | Streamlit multi-page app with SQLite storage |

## Datasets

| Dataset | Use |
|---|---|
| [Bitext Customer Support](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset) | Category classifier; benign examples for the injection detector |
| [deepset/prompt-injections](https://huggingface.co/datasets/deepset/prompt-injections) | Injection detector |
| [xTRam1/safe-guard-prompt-injection](https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection) | Injection detector |
| [jackhhao/jailbreak-classification](https://huggingface.co/datasets/jackhhao/jailbreak-classification) | Injection detector |

## Project structure

```
guarddesk/
├── Home.py              Entry point (dashboard)
├── pages/               Streamlit pages
├── core/                Application logic (database, guardrail, UI helpers)
├── config.py            Paths and thresholds
├── labels.py            Label definitions
├── models/              Trained models (not tracked, see below)
├── tests/               Model loading check
└── data/                Company FAQ and other runtime data
```

## Getting started

**Requirements:** Python 3.10–3.12

```bash
git clone https://github.com/<your-username>/guarddesk.git
cd guarddesk

python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # macOS / Linux

pip install -r requirements.txt
```

**Environment variables:** copy `.env.example` to `.env` and add your Groq API key.

```
GROQ_API_KEY=your_key_here
```

**Models:** trained model files are too large for GitHub. Download them from [this link](<MODEL_DOWNLOAD_LINK>) and place them as:

```
models/
├── category_v1.joblib
└── attack_v2/
    ├── config.json
    ├── model.safetensors
    └── ...
```

Verify that both models load:

```bash
python tests/test_models.py
```

**Run the app:**

```bash
streamlit run Home.py
```

The app opens at `http://localhost:8501`.

## Roadmap

- Integrate the trained detector and classifier into the ticket flow
- Agent dashboard with approve / edit / reject
- FAQ retrieval and AI-drafted replies
- Hallucination check and PII masking
- Voice tickets
- Security log and analytics pages

## Tech stack

Python · Streamlit · scikit-learn · Hugging Face Transformers · PyTorch · SQLite · Groq API