import requests

def fetch_repos(assignment_prefix):
    """
    TODO: Tri - Implement GitHub API fetch here.
    Should return a list of repo URLs (strings).
    """
    print(f" [Mock] Fetching repos via API for prefix: {assignment_prefix}...")
    
    mock_urls = [
        f"https://github.com/gvsucis/{assignment_prefix}-connor-and-val",
        f"https://github.com/gvsucis/{assignment_prefix}-spencer",
        f"https://github.com/gvsucis/{assignment_prefix}-john",
        f"https://github.com/gvsucis/{assignment_prefix}-superawesometeam"
    ]
    
    return mock_urls

def create_repos(class_roster_json):
    """
    TODO: Tri - Implement Repo creation here.
    """
    print(f" [Mock] Creating repos for {len(class_roster_json)} students...")
    return True