import argparse
import sys
import src.github_api as api
import src.git_local as git_ops

def main():
    parser = argparse.ArgumentParser(description="DIY GitHub Classroom Tool")
    
    parser.add_argument('--clone', type=str, help='Assignment prefix to clone (e.g., Lab-2)')
    parser.add_argument('--check', type=str, help='Scan current dir for commit message')
    
    args = parser.parse_args()

    if args.clone:
        print(f"--- Starting Clone Process for {args.clone} ---")
        urls = api.fetch_repos(args.clone)  # Call Tri's code
        git_ops.run_clone(urls)             # Call Sam's code
        
    elif args.check:
        print(f"--- Checking for commits matching: '{args.check}' ---")
        git_ops.scan_for_commits(".", args.check) # Call Sam's code
        
    else:
        parser.print_help()

if __name__ == "__main__":
    main()