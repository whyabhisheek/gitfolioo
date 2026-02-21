from typing import Any
from jinja2 import Environment, FileSystemLoader, select_autoescape
from pathlib import Path
from app.utils import logger


class PortfolioService:
    def __init__(self, templates_dir: str | None = None):
        if templates_dir is None:
            templates_dir = str(Path(__file__).parent.parent / "templates")
        
        self.env = Environment(
            loader=FileSystemLoader(templates_dir),
            autoescape=select_autoescape(["html", "xml"])
        )
    
    def filter_top_repos(
        self,
        repos: list[dict[str, Any]],
        top_n: int = 6
    ) -> list[dict[str, Any]]:
        sorted_repos = sorted(
            repos,
            key=lambda r: r.get("stargazers_count", 0),
            reverse=True
        )
        return sorted_repos[:top_n]
    
    def generate_portfolio_html(
        self,
        profile: dict[str, Any],
        repos: list[dict[str, Any]],
        theme: str = "modern"
    ) -> str:
        logger.info(f"Generating portfolio HTML with theme: {theme}")
        
        template_name = f"{theme}.html"
        
        try:
            template = self.env.get_template(template_name)
        except Exception:
            logger.warning(f"Template {template_name} not found, using modern")
            template = self.env.get_template("modern.html")
        
        top_repos = self.filter_top_repos(repos)
        
        html_content = template.render(
            profile=profile,
            repos=top_repos,
            repo_count=len(repos),
            total_stars=sum(r.get("stargazers_count", 0) for r in repos)
        )
        
        return html_content
    
    def generate_index_json(
        self,
        profile: dict[str, Any],
        repos: list[dict[str, Any]]
    ) -> str:
        import json
        
        top_repos = self.filter_top_repos(repos)
        
        data = {
            "username": profile.get("login"),
            "name": profile.get("name"),
            "bio": profile.get("bio"),
            "avatar_url": profile.get("avatar_url"),
            "profile_url": profile.get("html_url"),
            "public_repos": profile.get("public_repos", 0),
            "followers": profile.get("followers", 0),
            "following": profile.get("following", 0),
            "top_repos": [
                {
                    "name": r.get("name"),
                    "description": r.get("description"),
                    "stars": r.get("stargazers_count", 0),
                    "language": r.get("language"),
                    "url": r.get("html_url"),
                }
                for r in top_repos
            ]
        }
        
        return json.dumps(data, indent=2)
