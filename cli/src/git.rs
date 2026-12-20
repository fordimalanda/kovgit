use anyhow::{bail, Result};
use std::path::Path;
use std::process::Command;

fn run_git(args: &[&str]) -> Result<String> {
    let output = Command::new("git").args(args).output()?;
    if !output.status.success() {
        let err = String::from_utf8_lossy(&output.stderr);
        bail!("git {:?} a échoué : {}", args, err.trim());
    }
    Ok(String::from_utf8_lossy(&output.stdout).trim().to_string())
}

pub fn get_diff() -> Result<String> {
    // 1. Diff indexé (staged)
    let staged = run_git(&["diff", "--cached", "--unified=3"])?;
    if !staged.is_empty() {
        return Ok(staged);
    }
    // 2. Sinon diff non indexé
    let unstaged = run_git(&["diff", "--unified=3"])?;
    if unstaged.is_empty() {
        bail!("Aucune modification à analyser (git diff est vide).");
    }
    Ok(unstaged)
}

pub fn get_repo_name() -> String {
    if let Ok(root) = run_git(&["rev-parse", "--show-toplevel"]) {
        if let Some(name) = Path::new(&root).file_name() {
            return name.to_string_lossy().to_string();
        }
    }
    "repo".to_string()
}