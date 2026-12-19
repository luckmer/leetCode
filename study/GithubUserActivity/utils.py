class GithubHelper:
    @staticmethod
    def push_event(repo: str, payload: dict) -> str:
        branch = payload.get("ref", "").removeprefix("refs/heads/")
        return f"Pushed to {branch} in {repo}" if branch else f"Pushed to {repo}"

    @staticmethod
    def create_event(repo: str, payload: dict) -> str:
        ref_type = payload.get("ref_type", "something")
        ref = payload.get("ref") or ""
        return f"Created {ref_type} {ref} in {repo}".replace("  ", " ")

    @staticmethod
    def delete_event(repo: str, payload: dict) -> str:
        ref_type = payload.get("ref_type", "something")
        ref = payload.get("ref") or ""
        return f"Deleted {ref_type} {ref} in {repo}".replace("  ", " ")

    @staticmethod
    def pull_request_event(repo: str, payload: dict) -> str:
        action = payload.get("action", "updated").capitalize()
        return f"{action} a pull request in {repo}"

    @staticmethod
    def pull_request_review_event(repo: str, payload: dict) -> str:
        state = payload.get("review", {}).get("state", "")
        return f"Reviewed a pull request in {repo}" + (f" ({state})" if state else "")

    @staticmethod
    def issues_event(repo: str, payload: dict) -> str:
        action = payload.get("action", "updated").capitalize()
        return f"{action} an issue in {repo}"

    @staticmethod
    def watch_event(repo: str) -> str:
        return f"Starred {repo}"

    @staticmethod
    def get_github_response(event: dict) -> str:
        kind = event.get("type", "UnknownEvent")
        repo = event.get("repo", {}).get("name", "unknown repo")
        payload = event.get("payload", {})

        match kind:
            case "PushEvent":
                return GithubHelper.push_event(repo, payload)
            case "CreateEvent":
                return GithubHelper.create_event(repo, payload)
            case "DeleteEvent":
                return GithubHelper.delete_event(repo, payload)
            case "PullRequestEvent":
                return GithubHelper.pull_request_event(repo, payload)
            case "PullRequestReviewEvent":
                return GithubHelper.pull_request_review_event(repo, payload)
            case "IssuesEvent":
                return GithubHelper.issues_event(repo, payload)
            case "WatchEvent":
                return GithubHelper.watch_event(repo)
            case _:
                return f"{kind} in {repo}"
