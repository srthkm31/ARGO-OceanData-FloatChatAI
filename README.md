ARGO-OceanData-FloatChatAI

An AI-powered conversational interface for exploring Argo oceanographic data.

FloatChat allows users to query Core Argo ocean observations using natural language. It combines structured database queries, hybrid document retrieval, and an AI agent to answer oceanographic questions.

Tech Stack

Python – Core implementation

LangChain – Agent and tool orchestration

Google Gemini – Language model

Neon PostgreSQL – Structured Argo observation data

Pinecone – Vector database

Hugging Face – Sentence embeddings (all-MiniLM-L6-v2)

BM25 – Sparse retrieval

Tavily – External web search

Architecture

FloatChat uses three main information sources:

SQL Database: Retrieves numerical observations from the Core Argo dataset.

Hybrid RAG: Retrieves relevant information from official Argo documentation using dense and sparse search.

Web Search: Retrieves external information when required.

A Gemini-powered agent selects the appropriate tools based on the user's question.

Data Sources

Core Argo Dataset

Source: Argo Global Data Assembly Centres (GDAC)

Argo Data Selection Tool

Dataset scope: Indian Ocean Core Argo observations.

Stored records: 2,315,082.

The original data was processed and stored in Neon PostgreSQL.

Argo Documentation

The following official manuals were used to build the document knowledge base:

Argo Quality Control Manual for CTD and Trajectory Data

Argo DAC Profile Cookbook

Core-Argo DMQC Cookbook

Features

Natural-language querying of Argo observations.

SQL-based numerical data retrieval.

Hybrid search over official Argo documentation.

External information retrieval using web search.

AI-powered tool selection and response generation.
