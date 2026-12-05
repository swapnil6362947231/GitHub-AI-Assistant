
import asyncio
from pathlib import Path
from fastmcp import Client

SERVER_PATH = Path(__file__).resolve().with_name(
    "github_mcp_server.py"
)

async def main():

    async with Client(SERVER_PATH) as client:

        print("Connected to GitHub MCP Server!")

        # Test 1: Search repositories
        print("\n1. SEARCH REPOSITORIES")

        result = await client.call_tool(
            "search_repositories",
            {
                "query": "Python machine learning",
                "limit": 5
            }
        )

        print(result.data)

        # Test 2: Repository details
        print("\n2. REPOSITORY DETAILS")

        result = await client.call_tool(
            "get_repository_details",
            {
                "owner": "microsoft",
                "repo": "vscode"
            }
        )

        print(result.data)

        # Test 3: User repositories
        print("\n3. USER REPOSITORIES")

        result = await client.call_tool(
            "get_user_repositories",
            {
                "username": "swapnil6362947231",
                "limit": 5
            }
        )

        print(result.data)

        # Test 4: Repository issues
        print("\n4. REPOSITORY ISSUES")

        result = await client.call_tool(
            "get_repository_issues",
            {
                "owner": "langchain-ai",
                "repo": "langchain",
                "state": "open",
                "limit": 5
            }
        )

        print(result.data)

        # Test 5: Repository commits
        print("\n5. REPOSITORY COMMITS")

        result = await client.call_tool(
            "get_repository_commits",
            {
                "owner": "facebook",
                "repo": "react",
                "limit": 5
            }
        )

        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
