# Social-to-Lead Agentic Workflow

## Overview
This project implements a conversational AI agent for AutoStream, a SaaS platform for automated video editing. The agent interacts with users, answers queries using a knowledge base, and captures leads based on user intent.

## Features
- Intent Detection (Greeting, Pricing, High Intent)
- RAG-based Knowledge Retrieval (local JSON)
- Lead Capture System (Mock API)
- Multi-step conversational flow

## Tech Stack
- Python
- JSON (Knowledge Base)
- Rule-based NLP (Intent Detection)

## How to Run

1. Clone the repository:
   git clone <your-repo-link>

2. Navigate to folder:
   cd social-lead-agent

3. Activate virtual environment:
   source venv/bin/activate

4. Run the project:
   python app.py

## Architecture Explanation
This project uses a modular conversational agent architecture. Intent detection is implemented using rule-based logic for reliability. A local JSON file acts as the knowledge base, simulating a Retrieval-Augmented Generation (RAG) system. The agent dynamically retrieves pricing and policy information.

State is managed using a loop-based conversational flow, allowing multi-turn interaction. When high intent is detected, the agent collects user details and triggers a mock lead capture function.

This approach ensures simplicity, reliability, and real-world applicability.

## WhatsApp Integration (Concept)
To integrate with WhatsApp:
- Use Meta WhatsApp Business API
- Set up a Flask webhook server
- Receive incoming messages
- Pass messages to the agent
- Send responses back via API

## Demo Flow
1. User asks for pricing
2. Agent responds with plans
3. User shows high intent
4. Agent collects details
5. Lead is captured successfully