import os
import json
import subprocess
import re
import copy
from pathlib import Path
from typing import List, Dict, Optional


# --- CONFIGURATION ---
# Add your GitHub token if you plan to extract from GitHub API later
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")

IGNORED_FILES = [
    ":!*.lock", ":!package-lock.json", ":!Cargo.lock",
    ":!*.min.js", ":!*.map", ":!dist/*", ":!target/*"
]

SYSTEM_PROMPT = (
    "You are Kovgit, a specialized Git intelligence engine. "
    "Analyze the provided Git context and diff, and output ONLY the exact requested artifact "
    "without conversational filler. You MUST write the output in the language specified by the [LANG: XX] tag."
)

def run_git(repo_path: str, args: List[str]) -> str:
    """Execute a git command in a local repository and return clean stdout."""
    res = subprocess.run(
        ["git", "-C", repo_path] + args,
        capture_output=True, text=True, errors="replace"
    )
    return res.stdout.strip()

def format_chatml(task: str, lang: str, context: str, target_output: str) -> dict:
    """Format an input/output pair into standard ChatML format."""
    return {
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"[TASK: {task.upper()}] [LANG: {lang.upper()}]\n{context}"},
            {"role": "assistant", "content": target_output.strip()}
        ]
    }

def extract_commits_and_checks(repo_path: str, max_commits: int = 300) -> List[dict]:
    """Extract COMMIT and CHECK pairs from a local Git repository."""
    samples = []
    hashes = run_git(repo_path, ["log", "--no-merges", f"-n{max_commits}", "--pretty=format:%H"]).splitlines()
    repo_name = Path(repo_path).name

    for commit_hash in hashes:
        msg = run_git(repo_path, ["log", "-1", "--pretty=format:%B", commit_hash])
        # Skip overly short or generic commit messages
        if len(msg) < 12 or msg.lower().startswith(("wip", "merge", "update readme")):
            continue

        diff = run_git(repo_path, ["show", "--format=", "--unified=3", commit_hash, "--"] + IGNORED_FILES)
        if not diff or len(diff) > 15000:
            continue

        context = f"Repo: {repo_name}\nDiff:\n```diff\n{diff}\n```"
        
        # 1. COMMIT (English by default)
        samples.append(format_chatml("COMMIT", "en", context, msg))

        # 2. CHECK (Heuristics to detect common mistakes)
        added_lines = [line for line in diff.splitlines() if line.startswith("+")]
        warnings = []
        for line in added_lines:
            if "console.log" in line or "print(" in line: warnings.append("Debug print found")
            if "TODO" in line: warnings.append("Unresolved TODO")
            if re.search(r'(password|api_key|secret)\s*=\s*["\'][^"\']+["\']', line, re.I): warnings.append("Potential hardcoded secret")
        
        if warnings:
            check_out = "\n".join(f"- {w}" for w in set(warnings))
            samples.append(format_chatml("CHECK", "en", context, check_out))

    return samples

def extract_squashes(repo_path: str, window: int = 3) -> List[dict]:
    """Simulate the SQUASH task by grouping N consecutive commits."""
    samples = []
    hashes = run_git(repo_path, ["log", "--no-merges", "-n150", "--pretty=format:%H"]).splitlines()
    for i in range(0, len(hashes) - window, window):
        chunk = hashes[i:i + window]
        oldest, newest = chunk[-1], chunk[0]
        combined_diff = run_git(repo_path, ["diff", f"{oldest}^", newest, "--"] + IGNORED_FILES)
        if not combined_diff or len(combined_diff) > 15000: continue
        
        clean_target = run_git(repo_path, ["log", "-1", "--pretty=format:%s", newest])
        raw_msgs = run_git(repo_path, ['log', '--pretty=format:- %s', f'{oldest}^..{newest}'])
        context = f"Commits to squash:\n{raw_msgs}\n\nCombined Diff:\n```diff\n{combined_diff}\n```"
        
        samples.append(format_chatml("SQUASH", "en", context, clean_target))
    return samples

def build_dataset(repo_paths: List[str], output_file: str = "kovgit_train.jsonl"):
    """Build the JSONL training dataset across all configured local repositories."""
    all_samples = []
    
    for repo in repo_paths:
        if not os.path.isdir(os.path.join(repo, ".git")):
            print(f"[!] Skipped (not a Git repository): {repo}")
            continue
        
        print(f"[*] Extracting samples from {repo}...")
        all_samples.extend(extract_commits_and_checks(repo))
        all_samples.extend(extract_squashes(repo))

    # Example of how you would add a French sample manually for testing
    if all_samples:
        test_sample = copy.deepcopy(all_samples[0])
        test_sample["messages"][1]["content"] = test_sample["messages"][1]["content"].replace("[LANG: EN]", "[LANG: FR]")
        test_sample["messages"][2]["content"] = "FR: " + test_sample["messages"][2]["content"]
        all_samples.append(test_sample)

    with open(output_file, "w", encoding="utf-8") as f:
        for item in all_samples:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"[+] Done: {len(all_samples)} samples saved to {output_file}")

if __name__ == "__main__":
    LOCAL_REPOS = [
        "E:/projets_github/kiva-db/kiva-db",
        "E:/projets_github/fait/lith",
        "E:/projets_github/nyxj",
        "D:/kovgit/kovgit/repos/clap",
        "D:/kovgit/kovgit/repos/serde",
        "D:/kovgit/kovgit/repos/tokio",
        "D:/kovgit/kovgit/repos/vite",
        "D:/kovgit/kovgit/repos/fmt",
        "D:/kovgit/kovgit/repos/flask",
        "D:/kovgit/kovgit/repos/vscode",
        "D:/kovgit/kovgit/repos/rust",
    ]
    build_dataset(LOCAL_REPOS)