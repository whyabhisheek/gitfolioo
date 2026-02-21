# GitFolio - GitHub Portfolio Generator

A beautiful web application that generates stunning portfolios from GitHub profiles using FastAPI and modern web technologies.

## 🚀 Features

- **Beautiful Home Page**: Modern landing page with smooth animations
- **Portfolio Generation**: Create professional portfolios from GitHub profiles
- **Responsive Design**: Works perfectly on all devices
- **FastAPI Backend**: High-performance Python backend
- **Modern UI**: Clean, professional interface with beautiful templates

## 🛠️ Tech Stack

- **Backend**: FastAPI, Python
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern design principles
- **Icons**: Font Awesome 6
- **Fonts**: Google Fonts (Poppins, Inter, Crimson Text)
- **Deployment**: Vercel

## 📦 Installation & Setup

### Local Development

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd gitfolio
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file:
   ```env
   GITHUB_TOKEN=your_github_token_here
   ```

5. **Run the application**
   ```bash
   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

6. **Open in browser**
   ```
   http://localhost:8000
   ```

## 🚀 Deployment to Vercel

### Method 1: GitHub Integration (Recommended)

1. **Push your code to GitHub**
   ```bash
   git add .
   git commit -m "Ready for deployment"
   git push origin main
   ```

2. **Connect to Vercel**
   - Go to [vercel.com](https://vercel.com)
   - Sign in with your GitHub account
   - Click "New Project"
   - Import your GitHub repository

3. **Configure Deployment**
   - Vercel will automatically detect the Python project
   - The `vercel.json` and `api/index.py` files are already configured
   - Add environment variables in Vercel dashboard:
     - `GITHUB_TOKEN`: Your GitHub personal access token

4. **Deploy**
   - Click "Deploy"
   - Wait for deployment to complete
   - Your site will be live at `https://your-project.vercel.app`

### Method 2: Vercel CLI

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Deploy**
   ```bash
   vercel
   ```

4. **Set environment variables**
   ```bash
   vercel env add GITHUB_TOKEN
   ```

## 🔧 Configuration

### GitHub Token Setup

1. Go to [GitHub Settings > Developer settings > Personal access tokens](https://github.com/settings/tokens)
2. Generate a new token with `repo` and `user` permissions
3. Add the token to your environment variables

### Environment Variables

```env
GITHUB_TOKEN=your_github_personal_access_token
```

## 📁 Project Structure

```
gitfolio/
├── api/
│   └── index.py              # Vercel entry point
├── app/
│   ├── api/
│   │   └── routes.py         # API routes
│   ├── core/
│   │   ├── config.py         # Configuration
│   │   └── exceptions.py     # Custom exceptions
│   ├── services/
│   │   ├── github_client.py  # GitHub API client
│   │   ├── portfolio_service.py # Portfolio generation
│   │   └── deployment_service.py # Deployment logic
│   ├── templates/            # HTML templates
│   │   ├── index_beautiful.html    # Home page
│   │   ├── minimal_modern.html     # Portfolio template
│   │   └── error.html        # Error page
│   └── utils/
│       └── logging.py        # Logging utilities
├── requirements.txt          # Python dependencies
├── vercel.json              # Vercel configuration
└── .vercelignore           # Vercel ignore file
```

## 🎨 Templates

- **Home Page**: `index_beautiful.html` - Modern landing page with animations
- **Portfolio**: `minimal_modern.html` - Clean, professional portfolio template
- **Error Page**: `error.html` - Beautiful error handling

## 🌐 API Endpoints

- `GET /` - Home page
- `GET /portfolio/{username}` - Generate portfolio for GitHub user
- `POST /api/v1/generate` - Generate and deploy portfolio
- `GET /api/v1/portfolio/{username}` - Get portfolio data

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/gitfolio/issues) page
2. Create a new issue with detailed information
3. Contact the maintainers

---

**Made with ❤️ using FastAPI and modern web technologies**