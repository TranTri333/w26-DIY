import subprocess
import os

def run_clone(repo_urls):
    """
    TODO: Sam - Implement subprocess git clone here.
    """
    print(f" [Mock] Cloning {len(repo_urls)} repositories to local disk...")
    # Loop through the list to show what we "would" have cloned
    for url in repo_urls:
        print(f"   -> Cloning {url}")

def scan_for_commits(directory, message):
    """
    TODO: Sam - Implement directory scan here.
    """
    print(f" [Mock] Scanning '{directory}' for commit message: '{message}'")