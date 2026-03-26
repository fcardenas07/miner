import requests

BASE_URL = "https://api.github.com/search/repositories"


def get_repositories(language, page=1, per_page=5):
    params = {
        "q": f"language:{language} fork:false",
        "sort": "stars",
        "order": "desc",
        "per_page": per_page,
        "page": page,
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code != 200:
        print("Error API:", response.status_code)
        return []

    data = response.json()
    return [repo["clone_url"] for repo in data.get("items", [])]
