
# 🐙 MCP-Based GitHub AI Assistant

An AI-powered GitHub Assistant built using Python, Ollama, FastMCP, GitHub REST API and Streamlit.

This project allows users to interact with GitHub using natural language. The AI Agent understands user questions, selects appropriate MCP tools, retrieves information from GitHub and generates meaningful responses.

## 🚀 Project Overview

The MCP-Based GitHub AI Assistant connects a locally running Large Language Model (LLM) with GitHub through the Model Context Protocol (MCP).

Instead of manually searching GitHub, users can ask questions such as:

- Find popular Python machine learning repositories.
- Show my public GitHub repositories.
- Explain the details of microsoft/vscode.
- Find open issues in a repository.
- Show recent commits of a project.

The AI Agent automatically selects the appropriate GitHub tool and returns the results.

## ✨ Features

- Natural language interaction with GitHub.
- Local LLM integration using Ollama.
- MCP server and client architecture using FastMCP.
- Search public GitHub repositories.
- Retrieve repository details.
- Retrieve a user's public repositories.
- Fetch repository issues.
- Fetch recent repository commits.
- Streamlit-based chatbot interface.
- Conversation history.
- No paid LLM API required.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Ollama | Local LLM execution |
| Llama 3.2:3B | AI model |
| FastMCP | MCP server and client |
| GitHub REST API | GitHub data retrieval |
| Requests | HTTP API communication |
| Streamlit | Frontend interface |

## 🏗️ Project Architecture

User
  |
  v
Streamlit Frontend (app.py)
  |
  v
GitHub AI Agent (github_agent.py)
  |
  v
Ollama - Llama 3.2:3B
  |
  v
MCP Client
  |
  v
GitHub MCP Server
  |
  v
GitHub REST API
  |
  v
GitHub Data

## 📂 Project Structure

MCP-GitHub-AI-Assistant/
│
├── venv/
│
├── github_mcp_server.py
├── test_mcp_client.py
├── github_agent.py
├── app.py
│
├── requirements.txt
├── .gitignore
└── README.md

## 🔧 Installation and Setup

### 1. Clone the Repository

git clone https://github.com/swapnil6362947231/MCP-GitHub-AI-Assistant.git

cd MCP-GitHub-AI-Assistant

### 2. Create a Virtual Environment

python -m venv venv

### 3. Activate Virtual Environment

Windows PowerShell:

.\venv\Scripts\activate

### 4. Install Dependencies

pip install -r requirements.txt

### 5. Install Ollama

Download Ollama:

https://ollama.com/

### 6. Download the LLM Model

ollama pull llama3.2:3b

Verify the model:

ollama list

### 7. Run the MCP Server Test

python test_mcp_client.py

This verifies the MCP connection and available GitHub tools.

### 8. Run the AI Agent

python github_agent.py

### 9. Run the Streamlit Application

streamlit run app.py

Open the application in your browser:

http://localhost:8501

## 🔍 Available MCP Tools

### 1. search_repositories

Search public GitHub repositories by keyword, topic or programming language.

Example:

Find Python machine learning repositories.

### 2. get_repository_details

Retrieve information about a specific repository.

Example:

Show details of microsoft/vscode.

### 3. get_user_repositories

Retrieve public repositories belonging to a GitHub user.

Example:

Show my public repositories.

### 4. get_repository_issues

Retrieve open, closed or all issues from a repository.

Example:

Find open issues in langchain-ai/langchain.

### 5. get_repository_commits

Retrieve recent commits from a repository.

Example:

Show recent commits in facebook/react.

## 💬 Example Queries

- Find popular Python AI repositories.
- Show my GitHub repositories.
- Explain microsoft/vscode.
- Find open issues in langchain-ai/langchain.
- Show recent commits in facebook/react.

## 🧠 How It Works

1. The user enters a natural language question.
2. Ollama processes the question using Llama 3.2.
3. The AI Agent identifies the appropriate MCP tool.
4. The MCP Client calls the GitHub MCP Server.
5. The MCP Server executes the GitHub REST API request.
6. GitHub returns the requested information.
7. The result is sent back to Ollama.
8. Ollama generates a human-readable response.

## 🔐 Security

- The current implementation uses read-only GitHub operations.
- Public GitHub repositories can be accessed without authentication.
- Never commit environment variables or access tokens.
- Private repository access requires GitHub authentication.

## ⚠️ Limitations

- Currently supports public GitHub repositories.
- Retrieves information through five implemented MCP tools.
- Does not download or analyze all GitHub data.
- Does not currently modify repositories, issues or pull requests.
- Ollama must be installed and running locally.

## 🔮 Future Enhancements

- GitHub authentication and private repository access.
- Repository source code analysis.
- Pull request analysis.
- Branch and release information.
- Contributor analysis.
- AI-powered README generation.
- RAG-based repository code question answering.
- LangGraph-based advanced agent workflows.

## 👨‍💻 Author

**Swapnil Sambhaji Budake**

GitHub: https://github.com/swapnil6362947231

## 📄 License

This project is intended for educational and learning purposes.
