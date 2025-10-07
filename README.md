# Agentic RAG Agent

**Agentic RAG** is a chat application that combines retrieval-augmented generation with agentic workflows.
It allows users to ask questions based on custom knowledge bases, documents, and web data, retrieve context-aware answers, and maintain chat history across sessions.

> Note: Fork and clone this repository if needed

### 1. Create a virtual environment

```shell
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```shell
pip install -r cookbook/examples/streamlit_apps/agentic_rag/requirements.txt
```

### 3. Set up Ollama (Required)

This application now uses Ollama for both the language model and embeddings. Make sure you have Ollama installed and running locally.

1. **Install Ollama**: Visit [ollama.ai](https://ollama.ai) and install Ollama for your operating system.

2. **Pull the required models**:
```bash
# Pull the language model
ollama pull qwen3:4b

# Pull the embedding model  
ollama pull mxbai-embed-large:latest
```

3. **Start Ollama**: Make sure Ollama is running (it usually starts automatically after installation).

### 4. Configure API Keys (Optional)

For additional model providers (if you want to switch models in the UI):

```bash
export OPENAI_API_KEY=your_openai_key_here
export ANTHROPIC_API_KEY=your_anthropic_key_here
export GOOGLE_API_KEY=your_google_key_here
export GROQ_API_KEY=your_groq_key_here
```

### 5. Run PgVector

> Install [docker desktop](https://docs.docker.com/desktop/install/mac-install/) first.

- Run using a helper script

```shell
./cookbook/scripts/run_pgvector.sh
```

- OR run using the docker run command

```shell
docker run -d \
  -e POSTGRES_DB=ai \
  -e POSTGRES_USER=ai \
  -e POSTGRES_PASSWORD=ai \
  -e PGDATA=/var/lib/postgresql/data/pgdata \
  -v pgvolume:/var/lib/postgresql/data \
  -p 5532:5432 \
  --name pgvector \
  agnohq/pgvector:16
```

### 6. Run Agentic RAG App

```shell
streamlit run agentic_rag_streamlit/app.py
```

## 🔧 Customization

### Model Selection

The application supports multiple model providers:

- **Ollama (Default)** (qwen3:4b with mxbai-embed-large embedding)
- OpenAI (gpt-4o, o3-mini)
- Anthropic (claude-3-5-sonnet)
- Google (gemini-2.0-flash-exp)
- Groq (llama-3.3-70b-versatile)

### How to Use

- Open [localhost:8501](http://localhost:8501) in your browser.
- Upload documents or provide URLs (websites, csv, txt, and PDFs) to build a knowledge base.
- Enter questions in the chat interface and get context-aware answers.
- The app can also answer question using duckduckgo search without any external documents added.

### Troubleshooting

- **Ollama Connection Issues**: Ensure Ollama is running and the required models are downloaded. Check with `ollama list` to see installed models.
- **Docker Connection Refused**: Ensure `pgvector` containers are running (`docker ps`).
- **API Errors**: If using cloud providers, verify API keys are set correctly.

## 📚 Documentation

For more detailed information:

- [Agno Documentation](https://docs.agno.com)
- [Streamlit Documentation](https://docs.streamlit.io)

## 🤝 Support

Need help? Join our [Discord community](https://agno.link/discord)