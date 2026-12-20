mod commands;
mod engine;
mod git;

use anyhow::Result;
use clap::{Parser, Subcommand};

#[derive(Parser)]
#[command(name = "kovgit", version, about = "KovGit - Git intelligence engine")]
struct Cli {
    #[command(subcommand)]
    command: Commands,
}

#[derive(Subcommand)]
enum Commands {
    /// Génère un message de commit à partir du diff courant
    Commit {
        /// Langue de sortie (FR, EN, ES, PT)
        #[arg(long, default_value = "FR")]
        lang: String,

        /// Affiche seulement le message sans créer le commit
        #[arg(long)]
        dry_run: bool,
    },
}

fn main() -> Result<()> {
    let cli = Cli::parse();
    match cli.command {
        Commands::Commit { lang, dry_run } => commands::commit::run(&lang, dry_run),
    }
}