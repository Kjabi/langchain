# LangChain & Local RAG Experiments

Modular LLM experimentation using **LangChain**, local **Ollama** (`qwen2.5:3b`), and Retrieval-Augmented Generation (RAG) notebooks.

## Contents
- `main.py` — Local Ollama LLM inference via `langchain_community`
- `RAG/notebook/` — RAG prototyping notebooks

## Setup
```bash
pip install -r requirement.txt
ollama pull qwen2.5:3b
python3 main.py
```
