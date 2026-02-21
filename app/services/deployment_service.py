from app.services.github_client import GitHubClient
from app.services.portfolio_service import PortfolioService
from app.core.exceptions import (
    GitHubAPIError,
    ProfileNotFoundError,
)
from app.utils import logger


class DeploymentService:
    def __init__(self):
        self.github_client = GitHubClient()
        self.portfolio_service = PortfolioService()
    
    async def generate_and_deploy(
        self,
        username: str,
        theme: str = "modern"
    ) -> str:
        logger.info(f"Starting portfolio generation for user: {username}")
        
        profile = await self.github_client.get_user(username)
        
        repos = await self.github_client.get_user_repos(username)
        
        if not repos:
            logger.warning(f"No public repositories found for {username}")
        
        html_content = self.portfolio_service.generate_portfolio_html(
            profile=profile,
            repos=repos,
            theme=theme
        )
        
        index_json = self.portfolio_service.generate_index_json(
            profile=profile,
            repos=repos
        )
        
        repo_name = f"{username}-portfolio"
        logger.info(f"Creating repository: {repo_name}")
        
        repo_owner_str = profile.get("login")
        if not repo_owner_str:
            raise GitHubAPIError("Could not get username from profile")
        
        repo_owner_str_str = str(repo_owner_str)
        
        try:
            await self.github_client.create_repo(
                name=repo_name,
                description=f"Portfolio generated from GitHub profile of {username}"
            )
        except GitHubAPIError as e:
            logger.error(f"Failed to create repository: {e}")
            raise
        
        default_branch = await self.github_client.get_default_branch(
            repo_owner_str, repo_name
        )
        
        logger.info(f"Pushing portfolio files to {repo_name}")
        
        await self.github_client.create_or_update_file(
            owner=repo_owner_str,
            repo=repo_name,
            path="index.html",
            content=html_content,
            message="Add portfolio index.html",
            branch=default_branch
        )
        
        await self.github_client.create_or_update_file(
            owner=repo_owner_str,
            repo=repo_name,
            path="data.json",
            content=index_json,
            message="Add portfolio data.json",
            branch=default_branch
        )
        
        logger.info("Enabling GitHub Pages")
        await self.github_client.enable_github_pages(
            owner=repo_owner_str,
            repo=repo_name,
            branch=default_branch
        )
        
        portfolio_url = f"https://{username}.github.io/{repo_name}"
        logger.info(f"Portfolio deployed to: {portfolio_url}")
        
        return portfolio_url
    
    async def get_portfolio_data(self, username: str) -> dict:
        logger.info(f"Fetching portfolio data for: {username}")
        
        profile = await self.github_client.get_user(username)
        repos = await self.github_client.get_user_repos(username)
        
        # Return structured data for the preview
        return {
            "username": profile.get("login", username),
            "name": profile.get("name"),
            "bio": profile.get("bio"),
            "avatar_url": profile.get("avatar_url"),
            "profile_url": profile.get("html_url"),
            "public_repos": profile.get("public_repos", 0),
            "followers": profile.get("followers", 0),
            "following": profile.get("following", 0),
            "top_repos": [
                {
                    "name": repo.get("name"),
                    "description": repo.get("description"),
                    "html_url": repo.get("html_url"),
                    "stargazers_count": repo.get("stargazers_count", 0),
                    "language": repo.get("language")
                }
                for repo in repos[:10]  # Top 10 repos
            ]
        }
