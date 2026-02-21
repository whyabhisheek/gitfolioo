import asyncio
import httpx
from app.core.config import get_settings

async def test_repo_creation():
    settings = get_settings()
    token = settings.github_token

    headers = {
        'Authorization': f'Bearer {token}',
        'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28'
    }

    data = {
        'name': 'test-portfolio-repo-12345',
        'description': 'Test repository for portfolio generator',
        'private': False,
        'auto_init': True
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post('https://api.github.com/user/repos', headers=headers, json=data)
            print(f'Status: {response.status_code}')
            if response.status_code == 201:
                print('Repository created successfully!')
                repo = response.json()
                print(f'Repo: {repo.get("html_url")}')
            else:
                print(f'Error: {response.text}')
        except Exception as e:
            print(f'Exception: {e}')

if __name__ == "__main__":
    asyncio.run(test_repo_creation())