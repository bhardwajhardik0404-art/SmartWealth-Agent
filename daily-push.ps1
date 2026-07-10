param(
    [string]$Message = "Daily progress update"
)

Write-Host "Checking Git status..."

git status

Write-Host "Staging all changes..."
git add .

Write-Host "Creating commit..."
git commit -m $Message

Write-Host "Pushing to GitHub..."
git push

Write-Host "Done. Code pushed successfully."