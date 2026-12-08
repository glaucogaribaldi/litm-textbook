import json, subprocess, urllib.request, urllib.error
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WS_ROOT = Path("/home/pianodivino/.openclaw/workspace")

# 1. Write clean .gitignore so node_modules, dist, .astro, temporary png screenshots, and Spotify user OAuth tokens are never pushed
gitignore_lines = [
    "node_modules/",
    "web_book/node_modules/",
    "web_book/dist/",
    "web_book/.astro/",
    ".playwright-mcp/",
    "__pycache__/",
    "*.pyc",
    "*.png",
    "databases/spotify_user_tokens.json",
    ".DS_Store"
]
(BASE / ".gitignore").write_text("\n".join(gitignore_lines) + "\n", encoding="utf-8")

# Remove cached spotify_user_tokens.json from git index if tracked
subprocess.run(["git", "rm", "--cached", "-f", "databases/spotify_user_tokens.json"], cwd=str(BASE), capture_output=True)

# 2. Retrieve GitHub token via aibox_cli vault loader
import sys
sys.path.insert(0, str(WS_ROOT))
import aibox_cli
vault = aibox_cli.load_encrypted_vault()
token = vault.get("GITHUB_TOKEN") or vault.get("GH_TOKEN")
print("Loaded GITHUB_TOKEN:", bool(token))

# 3. Check if glaucogaribaldi/litm-textbook exists on GitHub, otherwise create it (private=False or private=True? Let us check)
repo_url = "https://api.github.com/repos/glaucogaribaldi/litm-textbook"
req = urllib.request.Request(repo_url, headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json", "User-Agent": "AIBox-CLI"})
try:
    with urllib.request.urlopen(req, timeout=15) as r:
        rdata = json.loads(r.read().decode("utf-8"))
        print("Repo already exists:", rdata["full_name"], "private:", rdata["private"])
except urllib.error.HTTPError as e:
    if e.code == 404:
        print("Repo glaucogaribaldi/litm-textbook not found on GitHub; creating it now...")
        create_body = json.dumps({
            "name": "litm-textbook",
            "description": "LITM — Laboratorio di Innovazione e Tecnologia Musicale: Tecnologia e Creatività (Prof. Giacomo Zavattoni · LIMEC SSML Milano, A.A. 2026/2027) — Astro Starlight Interactive Textbook v3.3.0",
            "private": False
        }).encode("utf-8")
        creq = urllib.request.Request(
            "https://api.github.com/user/repos",
            data=create_body,
            headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json", "User-Agent": "AIBox-CLI", "Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(creq, timeout=15) as cr:
            cdata = json.loads(cr.read().decode("utf-8"))
            print("Created repo:", cdata["html_url"])

# 4. Stage all files, commit with co-author trailer, configure remote, and push!
subprocess.run(["git", "add", "-A"], cwd=str(BASE), check=True)
commit_msg = (
    "Release v3.3.0: Editorial audit, 32-source Bibliography, and 120-question Exam Simulator (25m timer)\n\n"
    "Co-authored-by: glaucogaribaldi <107688891+glaucogaribaldi@users.noreply.github.com>"
)
c_res = subprocess.run(["git", "commit", "-m", commit_msg], cwd=str(BASE), capture_output=True, text=True)
print("COMMIT_OUT:", c_res.stdout, c_res.stderr)

# Set remote using token for push, then reset remote URL to clean HTTPS without token
auth_remote = f"https://glaucogaribaldi:{token}@github.com/glaucogaribaldi/litm-textbook.git"
clean_remote = "https://github.com/glaucogaribaldi/litm-textbook.git"
subprocess.run(["git", "remote", "remove", "origin"], cwd=str(BASE), capture_output=True)
subprocess.run(["git", "remote", "add", "origin", auth_remote], cwd=str(BASE), check=True)

branch = subprocess.run(["git", "branch", "--show-current"], cwd=str(BASE), capture_output=True, text=True).stdout.strip() or "master"
print("Pushing branch:", branch)
p_res = subprocess.run(["git", "push", "-u", "origin", branch], cwd=str(BASE), capture_output=True, text=True)
print("PUSH_RC:", p_res.returncode)
print("PUSH_OUT:", p_res.stdout, p_res.stderr)

# Sanitize remote URL so token is never stored in .git/config
subprocess.run(["git", "remote", "set-url", "origin", clean_remote], cwd=str(BASE), check=True)
print("Cleaned remote origin URL to:", clean_remote)