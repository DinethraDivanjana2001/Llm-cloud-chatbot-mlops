# AWS Cloud-Native LLM Chatbot with RAG + MLOps

> **Status**: 🚧 In Development - Phase 1: Foundation & Setup

A production-ready chatbot that answers questions from research papers using **Retrieval-Augmented Generation (RAG)** with local LLMs and AWS deployment.

## 🎯 Project Goals

- **Modern AI Stack**: LLM-powered Q&A (not classical NLP)
- **RAG Architecture**: Document-based retrieval with context injection
- **AWS Deployment**: Free Tier services (EC2, S3, CloudWatch)
- **MLOps Practices**: CI/CD, monitoring, versioning
- **Phased Ingestion**: Manual → arXiv API → Automated scheduling

## 🏗️ Architecture

```
User Query → FastAPI → RAG Pipeline → Ollama (Phi-3) → Response
                ↓
         [Document Store]
         [Vector DB (FAISS)]
         [S3 Storage]
```

## 🛠️ Tech Stack

- **Backend**: FastAPI, Python 3.10+
- **LLM**: Ollama (Phi-3 / Mistral)
- **RAG**: LangChain, FAISS
- **Cloud**: AWS (EC2, S3, CloudWatch, EventBridge)
- **CI/CD**: GitHub Actions
- **Containerization**: Docker

## 📋 Prerequisites

- Python 3.10 or higher
- Ollama installed locally
- AWS account (Free Tier)
- Git

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/DinethraDivanjana2001/cloud-native-research-doc-chatbot-aws.git
cd Aws-llm-chatbot-rag-mlops
```

### 2. Set up virtual environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment

```bash
cp .env.example .env
# Edit .env with your settings
```

### 5. Run the API

```bash
uvicorn api.main:app --reload
```

Visit `http://localhost:8000/docs` for interactive API documentation.

## 📁 Project Structure

```
Aws-llm-chatbot-rag-mlops/
├── api/              # FastAPI endpoints
├── rag/              # RAG pipeline components
├── llm/              # LLM integration
├── mlops/            # Cloud & monitoring
├── deployment/       # Docker & AWS configs
├── scripts/          # Utility scripts
├── tests/            # Automated tests
└── data/             # Sample documents
```

## 🧪 Testing

```bash
pytest tests/
```

## 📚 Documentation

- [Implementation Plan](docs/implementation_plan.md)
- [Project Structure Explained](docs/project_structure_explained.md)

## 🎓 Learning Objectives

This project demonstrates:
- ✅ RAG architecture implementation
- ✅ LLM integration patterns
- ✅ AWS cloud deployment
- ✅ MLOps best practices
- ✅ Production API design

## 📝 License

MIT

## 👤 Author

**Dinethra Rajapaksha**
- GitHub: [@DinethraDivanjana2001](https://github.com/DinethraDivanjana2001)
- LinkedIn: [Dinethra Rajapaksha](https://www.linkedin.com/in/dinethra-rajapaksha-7224b3365/)

---

**Note**: This is a learning project built for ML/AI job applications. It demonstrates modern LLM integration, cloud deployment, and MLOps practices.
