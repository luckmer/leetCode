import cmd

import requests
from utils import GithubHelper


class GithubUserActivity(cmd.Cmd):
    prompt = "github-cli: "

    def __init__(self):
        super().__init__()

    def precmd(self, line: str) -> str:
        command, sep, rest = line.strip().partition(" ")
        return command.replace("-", "_") + sep + rest

    def do_help(self, arg) -> None:
        print("================================================================")
        print("github-activity")

    @classmethod
    def request(cls, username: str):
        url = f"https://api.github.com/users/{username}/events"
        return requests.get(url, timeout=10)

    def do_github_activity(self, args: str) -> None:
        username = args.strip()
        if not username:
            print("missing user")
            return

        response = self.request(username)
        if response.status_code != 200:
            print(f"Error fetching events for {username}: {response.status_code}")
            return

        for event in response.json():
            print("-", GithubHelper.get_github_response(event))


if __name__ == "__main__":
    GithubUserActivity().cmdloop()
