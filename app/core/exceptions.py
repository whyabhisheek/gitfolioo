class GitHubAPIError(Exception):
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class RateLimitError(GitHubAPIError):
    def __init__(self, message: str = "GitHub API rate limit exceeded"):
        super().__init__(message, status_code=429)


class RepositoryCreationError(GitHubAPIError):
    def __init__(self, message: str = "Failed to create repository"):
        super().__init__(message, status_code=400)


class FilePushError(GitHubAPIError):
    def __init__(self, message: str = "Failed to push files to repository"):
        super().__init__(message, status_code=400)


class GitHubPagesError(GitHubAPIError):
    def __init__(self, message: str = "Failed to enable GitHub Pages"):
        super().__init__(message, status_code=400)


class ProfileNotFoundError(GitHubAPIError):
    def __init__(self, message: str = "GitHub profile not found"):
        super().__init__(message, status_code=404)
