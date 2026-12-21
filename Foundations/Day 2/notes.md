# https://github.com/rishabhdubey-jpg/ai-engineer-journey.git


Everything here is done from the terminal. Open Ubuntu (WSL). 

1. Set up GitHub login with SSH 

```
ssh-keygen -t ed25519 -C "you@example.com"     # press Enter 3 times 
cat ~/.ssh/id_ed25519.pub                      # copy the whole output 
```

On GitHub, go to Settings → SSH and GPG keys → New SSH key, paste it, and save. Test it: 



```
ssh -T git@github.com 
```

You should see a "successfully authenticated" message. 

2. Create the project locally 
```
cd ~ 
mkdir ai-engineer-journey 
cd ai-engineer-journey 
git init 
mkdir notes scripts 
touch .gitignore README.md 
```

Write the .gitignore using only the terminal: 

```
cat > .gitignore <<'EOF' 
.env 
venv/ 
__pycache__/ 
node_modules/ 
*.log 
EOF 
```

Write the README: 

Shell
```
cat > README.md <<'EOF' 
# AI Engineer Journey 
 
My daily learning log on the road to becoming an AI engineer. 
 
## Structure 
- `notes/`: one file per day (YYYY-MM-DD.md) 
- `scripts/`: helper scripts 



 
## Topics so far 
- Python + JS/TS basics 
- Git/GitHub + Linux terminal 
EOF 
```

3. The small bash script 

Create it with nano (so it has correct Linux line endings): 

Shell
```
nano scripts/new-note.sh 

Paste this, then press Ctrl+O, Enter, Ctrl+X: 

```
#!/usr/bin/env bash 
set -euo pipefail 
 
# Creates today's note from a template, if it doesn't exist yet. 
 
today=$(date +%F)                    # e.g. 2026-12-16 
file="notes/${today}.md" 
 
mkdir -p notes 
 
if [ -f "$file" ]; then 
  echo "Note already exists: $file" 
  exit 0 
fi 
 
cat > "$file" <<EOF 
# ${today} 
 
## What I learned 
- 



 
## What confused me 
- 
 
## Tomorrow 
- 
EOF 
 
echo "Created $file" 

What the unfamiliar lines mean: 

●​ #!/usr/bin/env bash tells the system "run this with bash". 
●​ set -euo pipefail makes the script stop at the first error instead of continuing 

blindly. It's a safety habit. 
●​ $(date +%F) runs a command and puts its output into the variable. 
●​ [ -f "$file" ] checks "does this file exist?". 

Make it runnable and use it: 

Shell
```
chmod +x scripts/new-note.sh 
./scripts/new-note.sh 
nano notes/$(date +%F).md        # fill in today's note 

4. First commit 
Shell
```
git status 
git add . 
git commit -m "Initial commit: README, gitignore, note script" 

5. Create the repo on GitHub and push 

On github.com, click New repository, name it ai-engineer-journey, and choose Public or 
Private. Do not tick "Add a README" (you already have one). Create it, then: 



Shell
```
git remote add origin git@github.com:YOUR_USERNAME/ai-engineer-
journey.git 
git branch -M main 
git push -u origin main 

(Replace YOUR_USERNAME with your GitHub username.) Refresh the page and your files should 
be there. 

6. The daily routine (the actual habit) 
Shell
```
cd ~/ai-engineer-journey 
./scripts/new-note.sh 
nano notes/$(date +%F).md 
git add notes/ 
git commit -m "Add notes for $(date +%F)" 
git push 

7. Practice a branch + PR + conflict (do this once, deliberately) 
Shell
```
git switch -c add-git-cheatsheet 
echo "# Git cheatsheet" > notes/git-cheatsheet.md 
git add . && git commit -m "Add git cheatsheet"     # note: && 
works in bash! 
git push -u origin add-git-cheatsheet 

Open the PR on GitHub, merge it, then back in the terminal: 

Shell
```
git switch main 
git pull 
git branch -d add-git-cheatsheet 

To create a conflict on purpose (so it's not scary later): edit line 1 of README.md on main, 
commit. Then switch to a new branch made from the previous commit, edit the same line 
differently, commit, and merge. Fix it using the steps in the conflicts section above. 



 

Common junior mistakes 
1.​ Committing secrets (.env, keys). Use .gitignore first. 
2.​ Working on main directly. Use a branch. 
3.​ Giant commits with 40 unrelated changes. Commit small and often. 
4.​ Panic on conflicts. They're normal. Read the markers calmly. 
5.​ git add . without checking git status and committing junk files. 
6.​ Force-pushing (git push --force) on shared branches. Don't. 
7.​ Editing bash scripts in Windows Notepad. You'll get ^M / bad interpreter errors. 

Recap 
●​ Git = snapshots + branches + collaboration. GitHub = the online home. 
●​ Daily loop: status → add → commit → push. 
●​ Linux basics (cd, ls, chmod, grep, pipes, curl, ssh) is the language servers speak. 
●​ Your repo ai-engineer-journey will become visible proof of consistency. 
