
import requests
from fastmcp import FastMCP

# ----------------------------------
# 1. Create MCP Server
# ----------------------------------

mcp = FastMCP("GitHub MCP Server")

BASE_URL = "https://api.github.com"


# ----------------------------------
# 2. GitHub API Helper Function
# ----------------------------------

def github_request(endpoint, params=None):

    url = f"{BASE_URL}/{endpoint}"

    headers = {
        "Accept": "application/vnd.github+json"
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:

        return {
            "error": str(e)
        }


# ----------------------------------
# 3. Search GitHub Repositories
# ----------------------------------

@mcp.tool
def search_repositories(
    query: str,
    limit: int = 5
) -> dict:
    """
    Search public GitHub repositories.

    Args:
        query: Repository name, topic or programming language.
        limit: Number of repositories to return.
    """

    limit = max(1, min(limit, 10))

    data = github_request(
        "search/repositories",
        {
            "q": query,
            "per_page": limit,
            "sort": "stars",
            "order": "desc"
        }
    )

    if "error" in data:
        return data

    repositories = []

    for repo in data.get("items", []):

        repositories.append({
            "name": repo["full_name"],
            "description": repo["description"],
            "stars": repo["stargazers_count"],
            "language": repo["language"],
            "url": repo["html_url"]
        })

    return {
        "total_count": data.get("total_count", 0),
        "repositories": repositories
    }


# ----------------------------------
# 4. Get Repository Details
# ----------------------------------

@mcp.tool
def get_repository_details(
    owner: str,
    repo: str
) -> dict:
    """
    Get details of a GitHub repository.

    Args:
        owner: Repository owner.
        repo: Repository name.
    """

    data = github_request(
        f"repos/{owner}/{repo}"
    )

    if "error" in data:
        return data

    return {
        "name": data.get("full_name"),
        "description": data.get("description"),
        "stars": data.get("stargazers_count"),
        "forks": data.get("forks_count"),
        "language": data.get("language"),
        "open_issues": data.get("open_issues_count"),
        "url": data.get("html_url")
    }


# ----------------------------------
# 5. Get User Repositories
# ----------------------------------

@mcp.tool
def get_user_repositories(
    username: str,
    limit: int = 5
) -> dict:
    """
    Get public repositories of a GitHub user.

    Args:
        username: GitHub username.
        limit: Maximum repositories.
    """

    limit = max(1, min(limit, 10))

    data = github_request(
        f"users/{username}/repos",
        {
            "per_page": limit,
            "sort": "updated"
        }
    )

    if "error" in data:
        return data

    return {
        "username": username,
        "repositories": [
            {
                "name": repo["name"],
                "description": repo["description"],
                "language": repo["language"],
                "stars": repo["stargazers_count"],
                "url": repo["html_url"]
            }
            for repo in data
        ]
    }


# ----------------------------------
# 6. Get Repository Issues
# ----------------------------------

@mcp.tool
def get_repository_issues(
    owner: str,
    repo: str,
    state: str = "open",
    limit: int = 5
) -> dict:
    """
    Get issues from a GitHub repository.

    Args:
        owner: Repository owner.
        repo: Repository name.
        state: open, closed or all.
        limit: Maximum number of issues.
    """

    if state not in ["open", "closed", "all"]:
        return {"error": "Invalid issue state"}

    limit = max(1, min(limit, 10))

    data = github_request(
        f"repos/{owner}/{repo}/issues",
        {
            "state": state,
            "per_page": limit
        }
    )

    if "error" in data:
        return data

    issues = []

    for issue in data:

        # Exclude pull requests
        if "pull_request" in issue:
            continue

        issues.append({
            "number": issue["number"],
            "title": issue["title"],
            "state": issue["state"],
            "url": issue["html_url"]
        })

    return {"issues": issues}


# ----------------------------------
# 7. Get Recent Commits
# ----------------------------------

@mcp.tool
def get_repository_commits(
    owner: str,
    repo: str,
    limit: int = 5
) -> dict:
    """
    Get recent commits from a repository.

    Args:
        owner: Repository owner.
        repo: Repository name.
        limit: Maximum commits.
    """

    limit = max(1, min(limit, 10))

    data = github_request(
        f"repos/{owner}/{repo}/commits",
        {
            "per_page": limit
        }
    )

    if "error" in data:
        return data

    commits = []

    for commit in data:

        commits.append({
            "sha": commit["sha"][:7],
            "message": commit["commit"]["message"],
            "author": commit["commit"]["author"]["name"],
            "url": commit["html_url"]
        })

    return {"commits": commits}


# ----------------------------------
# 8. Start MCP Server
# ----------------------------------

if __name__ == "__main__":

    mcp.run(transport="stdio")
