# Insight AI

Insight AI is an AI-powered data analytics engine that allows users to query structured datasets using natural language.

The application uses a local LLM to translate questions into structured JSON queries, while Pandas handles data filtering, aggregation and calculations.

## Features

- Natural language querying
- Local LLM inference
- Structured JSON generation
- Multiple data filters
- Data aggregation, grouping and sorting
- Query validation

## Tech Stack

- Python
- Pandas
- Ollama
- Qwen 2.5 1.5B

## Getting Started

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Ollama and download the model:

```bash
ollama pull qwen2.5:1.5b
```

Run the application:

```bash
python main.py
```

## Example Questions

- What is the total revenue?
- How many laptops were sold in the North region?
- Which product generated the most revenue?
- Show me revenue by region.

## Roadmap

- Interactive dashboard
- Dynamic data visualization
- Custom dataset uploads
- LLM accuracy evaluation
- REST API integration

## Status

Actively under development.