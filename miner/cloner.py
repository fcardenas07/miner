import os
import subprocess
import shutil
import uuid

TEMP_DIR = "temp_repos"


def clone_repo(url):
    if not os.path.exists(TEMP_DIR):
        os.makedirs(TEMP_DIR)

    repo_id = str(uuid.uuid4())
    repo_path = os.path.join(TEMP_DIR, repo_id)

    try:
        subprocess.run(
            ["git", "clone", "--depth", "1", url, repo_path],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return repo_path
    except Exception as e:
        print("Error clonando:", e)
        return None


def delete_repo(path):
    shutil.rmtree(path, ignore_errors=True)
