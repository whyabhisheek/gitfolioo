import asyncio
import httpx
from app.core.config import get_settings

async def test_token():
    settings = get_settings()
    token = settings.github_token
    print(f'Token: {token[:10]}...')

    headers = {
        'Authorization': f'Bearer {token}',
        'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28'
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get('https://api.github.com/user', headers=headers)
            print(f'Status: {response.status_code}')
            if response.status_code == 200:
                user = response.json()
                print(f'User: {user.get("login")}')
            else:
                print(f'Error: {response.text}')
        except Exception as e:
            print(f'Exception: {e}')

if __name__ == "__main__":
    asyncio.run(test_token())