# AI Research Agent

A multi-agent research system that autonomously researches any topic and generates a structured report.

## How it works
1. Research Agent - searches the web for information
2. Summarizer Agent - condenses the findings
3. Report Writer Agent - produces a structured markdown report

## Stack
- OpenAI Agents SDK
- OpenAI (gpt-4o-mini)
- WebSearchTool

## Setup
1. Clone the repo
2. pip install -r requirements.txt
3. Add your OpenAI API key to .env
4. Run python app.py