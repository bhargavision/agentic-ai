
# AI-Powered Customer Support Automation System

## Overview

This project is an AI-powered customer support automation system developed using **LangGraph**. It is designed to automate the handling of customer support requests by classifying customer queries, routing them to the appropriate support department, retrieving relevant information from company documents, maintaining conversation history using SQLite, and involving a human supervisor whenever approval is required.

The project was developed as part of an assignment to demonstrate the use of LangGraph for building multi-agent AI workflows.

---

## Features

* Accepts customer support queries through a simple command-line interface.
* Classifies customer requests into the appropriate support department.
* Routes queries automatically to specialized support agents.
* Retrieves relevant information using a Retrieval-Augmented Generation (RAG) approach.
* Stores customer conversations using SQLite memory.
* Recalls previous customer issues from stored conversation history.
* Includes a Human-in-the-Loop approval process for sensitive requests such as refunds and account closures.
* Uses a Supervisor Agent to review responses before presenting them to the customer.
* Supports continuous interaction until the user exits the application.

---

## Departments Supported

* **Sales**

  * Product information
  * Pricing plans
  * Subscription details

* **Technical Support**

  * Application crashes
  * Login issues
  * Installation problems
  * Configuration issues

* **Billing**

  * Payment issues
  * Invoice requests
  * Refund requests

* **Account**

  * Password reset
  * Profile updates
  * Account activation/deactivation

---

## Project Structure

```
Assignment2/
│
├── data/
├── database/
├── docs/
├── screenshots/
├── src/
│   ├── agents/
│   ├── graph/
│   ├── memory/
│   ├── rag/
│   └── utils/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Technologies Used

* Python 3
* LangGraph
* LangChain
* Ollama
* Qwen2.5:3b 
* SQLite
* FAISS (optional)
* PyPDF

---

## Installation

Extract the project ZIP.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

If you are using Ollama, make sure it is installed and running.

Pull the required model if it is not already available:

```bash
ollama pull qwen2.5:3b

Start the Ollama server:

ollama serve
```

---

## Running the Project

Navigate to the project directory and run:

```bash
python main.py
```

The application will prompt for your name and then continuously accept customer queries until you type:

```
exit
```

---

## Sample Queries

### Sales

```
What are the pricing plans available for your software?
```

### Account

```
I forgot my account password.
```

### Technical Support

```
My application crashes whenever I upload a file.
```

### Billing (Human Approval)

```
I need a refund for my annual subscription.
```

### Memory Recall

```
What was my previous support issue?
```

---

## Human-in-the-Loop

Certain requests require manual approval before a response is generated. These include:

* Refund requests
* Subscription cancellation
* Account closure
* Compensation requests
* Escalation to management

During execution, the application pauses and waits for approval before continuing.

---

## Memory

Customer conversations are stored in an SQLite database (`memory.db`).

This allows the system to remember previous interactions and answer questions such as:

```
What was my previous support issue?
```

---

## Workflow

The overall workflow is:

```
Customer Query
        │
        ▼
Intent Classification
        │
        ▼
Department Routing
        │
        ▼
RAG Context Retrieval
        │
        ▼
Specialized Support Agent
        │
        ├──────────────► Human Approval (if required)
        │
        ▼
Supervisor Agent
        │
        ▼
Final Customer Response
```

---

