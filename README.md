# ARGO-OceanData-FloatChatAI

**An AI-powered conversational interface for exploring Argo oceanographic data.**

FloatChat allows users to query Core Argo ocean observations using natural language. It combines structured database queries, hybrid document retrieval, and an AI agent to answer oceanographic questions.

## Tech Stack

- **Python** – Core implementation
- **LangChain** – Agent and tool orchestration
- **Google Gemini** – Language model
- **Neon PostgreSQL** – Structured Argo observation data
- **Pinecone** – Vector database
- **Hugging Face** – Sentence embeddings (`all-MiniLM-L6-v2`)
- **BM25** – Sparse retrieval
- **Tavily** – External web search

## Architecture

FloatChat uses three main information sources:

1. **SQL Database:** Retrieves numerical observations from the Core Argo dataset.
2. **Hybrid RAG:** Retrieves relevant information from official Argo documentation using dense and sparse search.
3. **Web Search:** Retrieves external information when required.

A Gemini-powered agent selects the appropriate tools based on the user's question.

## Data Sources

### Core Argo Dataset

- [Argo Global Data Assembly Centres (GDAC)](https://www.argodatamgt.org/DataAccess.html)
- [Argo Data Selection Tool](https://dataselection.euro-argo.eu/)

**Dataset scope:** Indian Ocean Core Argo observations.

**Records processed:** 2,315,082.

The original data was processed and stored in Neon PostgreSQL.

### Argo Documentation

The following official manuals were used to build the document knowledge base:

1. [Argo Quality Control Manual for CTD and Trajectory Data](https://doi.org/10.13155/33951)
2. [Argo DAC Profile Cookbook](https://doi.org/10.13155/41151)
3. [Core-Argo DMQC Cookbook](https://doi.org/10.13155/78994)

## Features

- Natural-language querying of Argo observations.
- SQL-based numerical data retrieval.
- Hybrid search over official Argo documentation.
- External information retrieval using web search.
- AI-powered tool selection and response generation.
