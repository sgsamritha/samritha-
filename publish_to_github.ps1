param(
    [string]$repoName = "dpta-data-processing",
    [string]$visibility = "public"
)

# Helper to publish repo to GitHub. Requires `git` and `gh` (GitHub CLI) installed locally.
# If `gh` is available, it will create the remote and push. Otherwise, prints manual commands.

function Has-Command($cmd) {
    $null -ne (Get-Command $cmd -ErrorAction SilentlyContinue)
}

if (Has-Command git -and Has-Command gh) {
    git init
    git add .
    git commit -m "Initial commit: Data Processing Starter Repo"
    gh repo create $repoName --$visibility --source=. --remote=origin --push
    Write-Host "Repository created and pushed to GitHub."
} elseif (Has-Command git) {
    git init
    git add .
    git commit -m "Initial commit: Data Processing Starter Repo"
    Write-Host "Run the following commands to create a GitHub repo and push:"
    Write-Host "1) Create a repo on GitHub web UI named: $repoName"
    Write-Host "2) Run these commands replacing <your-remote-url> with the GitHub repo URL:"
    Write-Host "   git remote add origin <your-remote-url>"
    Write-Host "   git branch -M main"
    Write-Host "   git push -u origin main"
} else {
    Write-Host "git is not installed on this system. Install git and optionally the GitHub CLI (gh)."
    Write-Host "Manual steps:"
    Write-Host "1) Install Git: https://git-scm.com/downloads"
    Write-Host "2) Create a repository on GitHub via the web UI"
    Write-Host "3) Run the git commands shown in the README to push your local files."
}
