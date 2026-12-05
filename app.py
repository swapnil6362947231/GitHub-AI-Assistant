
import asyncio
import streamlit as st

from github_agent import ask_github


# -----------------------------------
# 1. Page Configuration
# -----------------------------------

st.set_page_config(
    page_title="GitHub AI Assistant",
    page_icon="🐙",
    layout="wide"
)


# -----------------------------------
# 2. Application Header
# -----------------------------------

st.title("🐙 GitHub AI Assistant")

st.caption(
    "Explore GitHub repositories using Ollama, "
    "FastMCP and GitHub API."
)


# -----------------------------------
# 3. Initialize Session State
# -----------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent_messages" not in st.session_state:
    st.session_state.agent_messages = None


# -----------------------------------
# 4. Sidebar
# -----------------------------------

with st.sidebar:

    st.title("⚙️ Settings")

    st.subheader("AI Model")

    st.info("Ollama: llama3.2:3b")

    st.subheader("MCP Server")

    st.success("GitHub MCP Server")

    st.divider()

    st.subheader("Available MCP Tools")

    tools = [
        "🔍 Search Repositories",
        "📁 Repository Details",
        "👤 User Repositories",
        "🐛 Repository Issues",
        "📝 Repository Commits"
    ]

    for tool in tools:
        st.write(tool)

    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):

        st.session_state.messages = []
        st.session_state.agent_messages = None

        st.rerun()


# -----------------------------------
# 5. Welcome Message
# -----------------------------------

if not st.session_state.messages:

    st.info(
        "Welcome! Ask me anything about public "
        "GitHub repositories."
    )

    st.markdown("### Try these questions")

    st.markdown("""
    - Find popular Python AI repositories.
    - Show details of microsoft/vscode.
    - Show my GitHub repositories.
    - Find open issues in langchain-ai/langchain.
    - Show recent commits in facebook/react.
    """)


# -----------------------------------
# 6. Display Chat History
# -----------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# -----------------------------------
# 7. Chat Input
# -----------------------------------

question = st.chat_input(
    "Ask your GitHub question..."
)


# -----------------------------------
# 8. Process User Question
# -----------------------------------

if question:

    # Save user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Searching GitHub..."):

            try:

                answer, updated_messages = asyncio.run(
                    ask_github(
                        question,
                        st.session_state.agent_messages
                    )
                )

                # Save model conversation
                st.session_state.agent_messages = updated_messages

                # Display answer
                st.markdown(answer)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:

                error_message = f"Something went wrong: {error}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })
