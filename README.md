# Conversation AI using Google Agent Dev Kit

A conversational AI agent built using **Google Agent Development Kit (ADK)**. This agent connects to a local MySQL database, allowing users to execute natural language queries through a user-friendly interface.

---

## Pre

- **MySQL**: Ensure you have a MySQL instance running locally with sample data.
- **Python 3.9+**: Required for running the application.
- **Google ADK**: Install the Google Agent Development Kit. [Installation Guide](https://developers.google.com/agent-development-kit)

## Setup

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Create your local environment file from the sample template:
   ```bash
   cp .env.example .env
   ```
   Update [.env](.env) with your own values before running the app.
4. Start the app:
   ```bash
   adk web
   ```

---

## Sample MySQL Data:
<img width="1113" alt="image" src="https://github.com/user-attachments/assets/bb633283-b49b-4ad4-8f20-42ad6d2dddd9" />

## Run the Agent App
run - `adk web`

<img width="1072" alt="image" src="https://github.com/user-attachments/assets/20e494cc-f65f-4eec-8d38-bc422ce59583" />

## Output:
<img width="1427" alt="image" src="https://github.com/user-attachments/assets/1b045556-9d35-4dde-b99a-e14055982a28" />
<img width="1409" alt="image" src="https://github.com/user-attachments/assets/5ad29eb8-5f1b-49ab-8e78-29a65c1d161e" />
<img width="1418" alt="image" src="https://github.com/user-attachments/assets/5a0014a9-88fb-4da2-9227-c32520703535" />
<img width="1425" alt="image" src="https://github.com/user-attachments/assets/7f58e9b0-aae7-4812-92df-c79923d7f0db" />
