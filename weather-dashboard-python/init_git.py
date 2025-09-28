#!/usr/bin/env python3
"""
Initialize a new git repository for the Weather Dashboard project
Run this script when you're ready to create a new git repository
"""

import subprocess
import os

def init_git_repo():
    """Initialize a new git repository"""
    try:
        # Initialize git repository
        subprocess.run(["git", "init"], check=True)
        print("✅ Git repository initialized")
        
        # Add all files
        subprocess.run(["git", "add", "."], check=True)
        print("✅ Files added to git")
        
        # Create initial commit
        subprocess.run([
            "git", "commit", "-m", 
            "Initial commit: Python Weather Dashboard with Streamlit"
        ], check=True)
        print("✅ Initial commit created")
        
        print("\n🎉 Git repository successfully created!")
        print("\n📝 Next steps:")
        print("1. Create a repository on GitHub/GitLab/etc.")
        print("2. Add remote: git remote add origin <your-repo-url>")
        print("3. Push code: git push -u origin main")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error initializing git: {e}")
        print("Make sure git is installed and available in PATH")
    except FileNotFoundError:
        print("❌ Git not found. Please install git first:")
        print("https://git-scm.com/downloads")

def main():
    print("🔧 Git Repository Initializer")
    print("=" * 30)
    
    # Check if already a git repo
    if os.path.exists('.git'):
        print("❌ This directory already contains a git repository")
        print("Remove .git folder first if you want to reinitialize")
        return
    
    response = input("Initialize new git repository? (y/N): ").lower().strip()
    if response in ['y', 'yes']:
        init_git_repo()
    else:
        print("👋 Git initialization cancelled")

if __name__ == "__main__":
    main()