use anyhow::Result;
use std::io::{self, Write};
use std::process::Command;

pub fn run(lang: &str, dry_run: bool) -> Result<()> {
    let diff = crate::git::get_diff()?;
    let repo = crate::git::get_repo_name();

    println!("Analyse de {} caractères de diff dans '{}'...", diff.len(), repo);
    let message = crate::engine::generate("COMMIT", lang, &repo, &diff)?;

    println!("\nMessage proposé :\n{}\n", message);

    if dry_run {
        println!("(--dry-run : aucun commit créé)");
        return Ok(());
    }

    print!("Appliquer ce commit ? [y/N] ");
    io::stdout().flush()?;
    let mut input = String::new();
    io::stdin().read_line(&mut input)?;

    if input.trim().eq_ignore_ascii_case("y") {
        let status = Command::new("git")
            .args(["commit", "-m", &message])
            .status()?;
        if !status.success() {
            anyhow::bail!("git commit a échoué.");
        }
        println!("✅ Commit créé.");
    } else {
        println!("Annulé.");
    }
    Ok(())
}