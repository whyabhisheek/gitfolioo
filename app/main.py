from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.api.routes import router
from app.utils import logger
from app.core.config import get_settings
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request
from pathlib import Path
from app.services.github_client import GitHubClient
from app.core.exceptions import GitHubAPIError, ProfileNotFoundError


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    if not settings.github_token:
        logger.warning("GitHub token not configured. Set GITHUB_TOKEN in .env file.")
    else:
        logger.info("GitHub token configured successfully")
    yield


app = FastAPI(
    title="GitHub Portfolio Auto Generator",
    description="Generate and deploy a static portfolio from any GitHub profile",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1", tags=["portfolio"])
templates = Jinja2Templates(directory="app/templates")
BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index_beautiful.html", {"request": request})


@app.get("/portfolio/{username}", response_class=HTMLResponse)
async def portfolio(request: Request, username: str):
    try:
        github_client = GitHubClient()
        profile = await github_client.get_user(username)
        repos = await github_client.get_user_repos(username)

        return templates.TemplateResponse(
            "minimal_modern.html",
            {
                "request": request,
                "profile": profile,
                "repos": repos
            }
        )
    except ProfileNotFoundError:
        return templates.TemplateResponse(
            "error.html",
            {
                "request": request,
                "error": "Profile not found",
                "message": f"GitHub user '{username}' not found."
            },
            status_code=404
        )
    except GitHubAPIError as e:
        return templates.TemplateResponse(
            "error.html",
            {
                "request": request,
                "error": "API Error",
                "message": str(e)
            },
            status_code=500
        )
