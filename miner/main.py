import os
import re
import time
import json
import redis
import random

from github_api import get_repositories
from cloner import clone_repo, delete_repo
from parsers import extract_names


r = redis.Redis(host="redis", port=6379, decode_responses=True)


def split_words(name):
    parts = name.split("_")
    words = []

    for part in parts:
        matches = re.findall(r"[A-Z]?[a-z]+", part)
        words.extend([m.lower() for m in matches])

    return words


def get_source_files(repo_path):
    valid_extensions = (".py", ".java")
    files_list = []

    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith(valid_extensions):
                files_list.append(os.path.join(root, file))

    return files_list


def process_repo(repo):
    repo_url = repo["url"]
    language = repo["language"]

    repo_path = clone_repo(repo_url)
    if not repo_path:
        return None

    try:
        collected_words = []
        files = get_source_files(repo_path)

        for file in files:
            names = extract_names(file)

            for name in names:
                words = split_words(name)
                collected_words.extend(words)

        return {
            "repo": repo_url,
            "language": language,
            "words": collected_words,
        }

    finally:
        delete_repo(repo_path)


def emit_words(payload):
    if not payload or not payload["words"]:
        return

    try:
        r.rpush("words_queue", json.dumps(payload))
        print(
            f"Repo procesado: {payload['repo']} ({payload['language']}) - {len(payload['words'])} palabras"
        )
    except Exception as e:
        print("Error enviando a Redis:", e)


def main():
    print("=== MINER RUNNING ===")

    page = 1

    while True:
        repos = []
        repos += [
            {"url": r, "language": "Python"}
            for r in get_repositories("Python", page=page, per_page=50)
        ]
        repos += [
            {"url": r, "language": "Java"}
            for r in get_repositories("Java", page=page, per_page=50)
        ]

        random.shuffle(repos)

        if not repos:
            print("No more repos, restarting from page 1...")
            page = 1
            continue

        for repo in repos:
            print(f"\nProcesando: {repo['url']} ({repo['language']})")

            payload = process_repo(repo)
            emit_words(payload)

            time.sleep(1)

        page += 1


if __name__ == "__main__":
    main()
