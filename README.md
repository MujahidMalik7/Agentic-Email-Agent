# Agentic Email Agent

An AI-powered email agent that automatically classifies incoming emails and drafts intelligent responses using **Groq (LLaMA 3.3 70B)** and **RAG (Retrieval-Augmented Generation)**.

## How It Works

1. **Reads** an email from the `emails/` folder
2. **Classifies** it using an LLM — extracting sender, summary, priority, category, urgency, and whether it's a sales lead
3. **If it's a sales lead** — uses RAG to pull relevant context from the company knowledge base (`knowledge_base/company_info.txt`) via FAISS vector search
4. **Drafts a response** tailored to the email's classification and context
5. **If spam** — flags it and skips drafting

## Project Structure

```
Agentic_AI_Email_Agent/
│
├── main.py               # Entry point — orchestrates the full pipeline
├── classifier.py         # Email classification using Groq + Pydantic
├── drafter.py            # Response drafting using Groq
├── rag.py                # RAG pipeline — chunking, FAISS indexing, search
│
├── emails/               # Input emails (email1.txt to email5.txt)
├── knowledge_base/       # company_info.txt used for RAG context
│
├── .env                  # API keys (not tracked in git)
├── .gitignore
└── requirements.txt
```

## Tech Stack

- **[Groq API](https://groq.com/)** — LLaMA 3.3 70B for classification and response drafting
- **[FAISS](https://github.com/facebookresearch/faiss)** — Vector similarity search for RAG
- **[SentenceTransformers](https://www.sbert.net/)** — `all-MiniLM-L6-v2` for text embeddings
- **[Pydantic](https://docs.pydantic.dev/)** — Structured output validation for email analysis
- **[python-dotenv](https://pypi.org/project/python-dotenv/)** — Environment variable management

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/MujahidMalik7/Agentic-Email-Agent.git
cd Agentic-Email-Agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Create a `.env` file
```
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Run the agent
```bash
python main.py
```

> To test with a different email, change the file path in `main.py`:
> ```python
> email_content = extract_email('emails/email1.txt')
> ```

## Email Categories

| Category | Behavior |
|----------|----------|
| `sales` (is_lead=True) | RAG context fetched → response drafted |
| `support` / `billing` | Response drafted without RAG |
| `spam` | Flagged, no response drafted |

## Author

**Muhammad Mujahid Tufail**  
Sales Team, TechNova Solutions  
mujahidtufail726@gmail.com
