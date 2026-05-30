from locust import HttpUser, task, between
import json


USERNAME = "testuser2"
PASSWORD = "123456"


class LibraryUser(HttpUser):
    """
    Симулює користувача який:
    1. При старті — логіниться і отримує JWT токен
    2. Постійно робить GET /books/ з токеном
    """

    wait_time = between(1, 3)

    def on_start(self):
        """Викликається один раз при старті кожного віртуального юзера."""
        response = self.client.post(
            "/auth/login",
            data={"username": USERNAME, "password": PASSWORD},
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )

        if response.status_code == 200:
            token = response.json().get("access_token")
            self.headers = {"Authorization": f"Bearer {token}"}
        else:
            self.headers = {}

    @task(3)
    def get_books(self):
        """GET /books/ — основний тест, вага 3 (найчастіший запит)."""
        self.client.get(
            "/books/",
            headers=self.headers,
            name="GET /books/",
        )

    @task(1)
    def get_books_with_pagination(self):
        """GET /books/?limit=5&offset=0 — тест пагінації, вага 1."""
        self.client.get(
            "/books/?limit=5&offset=0",
            headers=self.headers,
            name="GET /books/ (pagination)",
        )
