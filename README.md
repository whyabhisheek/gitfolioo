# GitHub Portfolio Auto Generator

A production-ready FastAPI backend application that automatically generates and deploys a static portfolio website from any GitHub profile.

## Features

- Fetches GitHub profile and repository data using GitHub REST API
- Filters top repositories based on stars
- Generates static HTML portfolio using Jinja2 templates
- Creates a new GitHub repository automatically
- Pushes generated HTML files to the new repository
- Enables GitHub Pages automatically
- Returns the deployed live URL

## Architecture

```
app/
├── main.py              # FastAPI application entry point
├── api/
│   └── routes.py        # API endpoints
├── services/
│   ├── github_client.py      # GitHub API client
│   ├── portfolio_service.py  # HTML generation
│   └── deployment_service.py # Deployment orchestration
├── core/
│   ├── config.py       # Configuration management
│   └── exceptions.py   # Custom exceptions
├── templates/
│   ├── modern.html     # Modern portfolio theme
│   └── minimal.html   # Minimal portfolio theme
└── utils/
    ├── logging.py      # Logging configuration
    └── helpers.py      # Utility functions
```

## Prerequisites

- Python 3.10+
- GitHub Personal Access Token

## Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd github-portfolio-generator
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
```

5. Edit `.env` and add your GitHub Personal Access Token:
```
GITHUB_TOKEN=your_github_personal_access_token_here
```

### Creating a GitHub Personal Access Token

1. Go to GitHub Settings > Developer settings > Personal access tokens
2. Click "Generate new token (classic)"
3. Give it a name and select the following scopes:
   - `repo` (Full control of private repositories)
   - `read:user` (Read user profile data)
4. Copy the generated token and add it to `.env`

## Running the Application

### Development
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Production
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

### POST /api/v1/generate

Generate and deploy a portfolio for a GitHub user.

**Request Body:**
```json
{
  "username": "octocat",
  "theme": "modern"
}
```

**Response:**
```json
{
  "status": "success",
  "portfolio_url": "https://octocat.github.io/octocat-portfolio"
}
```

### GET /api/v1/portfolio/{username}

Get structured JSON data of processed GitHub profile.

**Response:**
```json
{
  "username": "octocat",
  "name": "The Octocat",
  "bio": "GitHub's mascot",
  "avatar_url": "https://avatars.githubusercontent.com/u/583231?v=4",
  "profile_url": "https://github.com/octocat",
  "public_repos": 8,
  "followers": 8438,
  "following": 9,
  "top_repos": [
    {
      "name": "git-consortium",
      "description": "This is a demo...",
      "stars": 142,
      "language": "Python",
      "url": "https://github.com/octocat/git-consortium"
    }
  ]
}
```

## Themes

### Modern Theme
A dark-themed, feature-rich portfolio with:
- Avatar and profile header
- Stats display (repos, followers, following, total stars)
- Repository cards with stars and language info
- Responsive design

### Minimal Theme
A clean, minimalist portfolio with:
- Simple profile header
- Basic stats
- Clean repository list
- Minimal styling

## Security

- GitHub token is stored in environment variables only
- No secrets are hardcoded
- API rate limits are handled
- Proper exception handling with appropriate HTTP status codes

## Logging

The application uses Python's logging module. Logs are output to stdout in JSON format with timestamps.

## Error Handling

The application handles the following error cases:
- Profile not found (404)
- GitHub API rate limit exceeded (429)
- Repository creation failures (400)
- File push failures (400)
- GitHub Pages enable failures (400)

## License

MIT
