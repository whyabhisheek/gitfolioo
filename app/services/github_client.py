from typing import Any
import httpx
from app.core.config import get_settings
from app.core.exceptions import (
    GitHubAPIError,
    RateLimitError,
    ProfileNotFoundError,
    RepositoryCreationError,
    FilePushError,
    GitHubPagesError,
)
from app.utils import logger


class GitHubClient:
    BASE_URL = "https://api.github.com"
    
    def __init__(self):
        self.settings = get_settings()
        self.token = self.settings.github_token
        if not self.token:
            raise ValueError("GitHub token is not configured")
    
    def _get_headers(self) -> dict[str, str]:
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers
    
    async def _request(
        self,
        method: str,
        endpoint: str,
        **kwargs: Any
    ) -> dict[str, Any]:
        url = f"{self.BASE_URL}{endpoint}"
        timeout = httpx.Timeout(self.settings.github_api_timeout, connect=10.0)
        
        async with httpx.AsyncClient(timeout=timeout) as client:
            try:
                response = await client.request(
                    method=method,
                    url=url,
                    headers=self._get_headers(),
                    **kwargs
                )
                
                if response.status_code == 404:
                    raise ProfileNotFoundError("Resource not found")
                
                if response.status_code == 403:
                    if "rate limit" in response.text.lower():
                        raise RateLimitError()
                    raise GitHubAPIError("Forbidden: " + response.text, 403)
                
                if response.status_code == 429:
                    raise RateLimitError()
                
                response.raise_for_status()
                return response.json() if response.text else {}
                
            except httpx.TimeoutException:
                logger.error(f"Request timeout: {url}")
                raise GitHubAPIError("Request timeout", 408)
            except httpx.RequestError as e:
                logger.error(f"Request error: {e}")
                raise GitHubAPIError(f"Request failed: {str(e)}")

    async def get_user(self, username: str) -> dict[str, Any]:
        logger.info(f"Fetching GitHub user: {username}")
        return await self._request("GET", f"/users/{username}")

    async def get_user_repos(
        self,
        username: str,
        sort: str = "stars",
        per_page: int = 100
    ) -> Any:
        logger.info(f"Fetching repositories for user: {username}")
        return await self._request(
            "GET",
            f"/users/{username}/repos",
            params={"sort": sort, "per_page": per_page}
        )

    async def create_repo(
        self,
        name: str,
        description: str,
        private: bool = False
    ) -> dict[str, Any]:
        logger.info(f"Creating repository: {name}")
        data = {
            "name": name,
            "description": description,
            "private": private,
            "auto_init": True,
        }
        try:
            return await self._request("POST", "/user/repos", json=data)
        except GitHubAPIError as e:
            if "name already exists" in e.message.lower():
                logger.warning(f"Repository {name} already exists, fetching it")
                return await self._request("GET", f"/user/repos/{name}")
            raise RepositoryCreationError(e.message)

    async def get_default_branch(self, owner: str, repo: str) -> str:
        logger.info(f"Getting default branch for {owner}/{repo}")
        result = await self._request("GET", f"/repos/{owner}/{repo}")
        return result.get("default_branch", "main")

    async def get_branch_sha(
        self,
        owner: str,
        repo: str,
        branch: str
    ) -> str:
        logger.info(f"Getting branch SHA for {owner}/{repo}/{branch}")
        result = await self._request(
            "GET",
            f"/repos/{owner}/{repo}/branches/{branch}"
        )
        return result["commit"]["sha"]

    async def create_or_update_file(
        self,
        owner: str,
        repo: str,
        path: str,
        content: str,
        message: str,
        branch: str,
        sha: str | None = None
    ) -> dict[str, Any]:
        from app.utils.helpers import encode_base64
        
        logger.info(f"Pushing file {path} to {owner}/{repo}")
        
        data = {
            "message": message,
            "content": encode_base64(content),
            "branch": branch,
        }
        if sha:
            data["sha"] = sha
        
        try:
            return await self._request(
                "PUT",
                f"/repos/{owner}/{repo}/contents/{path}",
                json=data
            )
        except GitHubAPIError as e:
            raise FilePushError(f"Failed to push file: {e.message}")

    async def enable_github_pages(
        self,
        owner: str,
        repo: str,
        branch: str = "main"
    ) -> dict[str, Any]:
        logger.info(f"Enabling GitHub Pages for {owner}/{repo}")
        
        data = {
            "source": {
                "branch": branch,
                "path": "/"
            }
        }
        
        try:
            return await self._request(
                "POST",
                f"/repos/{owner}/{repo}/pages",
                json=data
            )
        except GitHubAPIError as e:
            if "already exists" in e.message.lower() or "was previously configured" in e.message.lower():
                logger.warning(f"GitHub Pages already enabled for {owner}/{repo}")
                return {"status": "already_enabled"}
            raise GitHubPagesError(f"Failed to enable GitHub Pages: {e.message}")
