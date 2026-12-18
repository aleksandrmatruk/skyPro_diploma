import requests

from config import BASE_URL, TOKEN


class YouGileApi:
    def __init__(self) -> None:
        self.base_url = BASE_URL
        self.headers = {
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json"
        }

    def get_users(self) -> requests.Response:
        return requests.get(f"{self.base_url}/users", headers=self.headers)

    def create_task(self, title: str, column_id: str) -> requests.Response:
        payload = {
            "title": title,
            "columnId": column_id
        }
        return requests.post(f"{self.base_url}/tasks", headers=self.headers, json=payload)
