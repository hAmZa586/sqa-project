import requests
from utils.config import API_URL


class APIClient:
    """Minimal REST client for the project API.

    The client is intentionally simple to keep the networking layer easy to
    extend for additional endpoints.
    """

    def get_users(self):
        """Fetch the users endpoint and return the HTTP response."""
        return requests.get(f"{API_URL}/users")

    def get_user(self, user_id):
        """Fetch a single user by ID."""
        return requests.get(f"{API_URL}/users/{user_id}")
