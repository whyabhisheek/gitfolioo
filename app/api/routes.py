from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel, Field
from app.services.deployment_service import DeploymentService
from app.core.exceptions import (
    GitHubAPIError,
    ProfileNotFoundError,
    RateLimitError,
)
from app.utils import logger


router = APIRouter()


class GenerateRequest(BaseModel):
    username: str = Field(..., min_length=1, max_length=100)
    theme: str = Field(default="modern", pattern="^(modern|minimal)$")


class GenerateResponse(BaseModel):
    status: str
    portfolio_url: str


class PortfolioResponse(BaseModel):
    username: str
    name: str | None
    bio: str | None
    avatar_url: str
    profile_url: str
    public_repos: int
    followers: int
    following: int
    top_repos: list[dict]


async def generate_portfolio_background(
    username: str,
    theme: str
) -> str:
    service = DeploymentService()
    return await service.generate_and_deploy(username, theme)


@router.post("/generate", response_model=GenerateResponse)
async def generate_portfolio(
    request: GenerateRequest,
    background_tasks: BackgroundTasks
):
    logger.info(f"Received generate request for: {request.username}, theme: {request.theme}")
    
    try:
        service = DeploymentService()
        
        portfolio_url = await service.generate_and_deploy(
            username=request.username,
            theme=request.theme
        )
        
        return GenerateResponse(
            status="success",
            portfolio_url=portfolio_url
        )
        
    except ProfileNotFoundError as e:
        logger.error(f"Profile not found: {request.username}")
        raise HTTPException(status_code=404, detail=str(e))
    except RateLimitError as e:
        logger.error("GitHub API rate limit exceeded")
        raise HTTPException(status_code=429, detail=str(e))
    except GitHubAPIError as e:
        logger.error(f"GitHub API error: {e}")
        raise HTTPException(status_code=e.status_code, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/portfolio/{username}")
async def get_portfolio(username: str):
    logger.info(f"Fetching portfolio data for: {username}")
    
    try:
        service = DeploymentService()
        data = await service.get_portfolio_data(username)
        return data
        
    except ProfileNotFoundError as e:
        logger.error(f"Profile not found: {username}")
        raise HTTPException(status_code=404, detail=str(e))
    except RateLimitError as e:
        logger.error("GitHub API rate limit exceeded")
        raise HTTPException(status_code=429, detail=str(e))
    except GitHubAPIError as e:
        logger.error(f"GitHub API error: {e}")
        raise HTTPException(status_code=e.status_code, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
