git init
git add .
try { git commit -m "first commit" } catch {}
git branch -M main
git remote set-url origin https://github.com/Sneh519/Harry-Potter-Inspired-Invisibility-Cloak.git
if ($LASTEXITCODE -ne 0) {
    git remote add origin https://github.com/Sneh519/Harry-Potter-Inspired-Invisibility-Cloak.git
}
git push -u origin main > push_out.txt 2>&1
