# Kovgit

Kovgit is a specialized Git intelligence engine and CLI tool designed to automate and standardize software development workflows. Powered by a fine-tuned 3B language model, Kovgit analyzes code diffs to generate precise commit messages, Pull Requests, Issues, and more, operating entirely from the command line.

## Features

Kovgit strictly focuses on the Git lifecycle and provides eight core commands:
- `kovgit commit`: Generates Conventional Commit messages from staged diffs.
- `kovgit split`: Divides large, mixed changes into atomic, logical commits.
- `kovgit pr`: Drafts complete Pull Request titles and descriptions.
- `kovgit issue`: Creates structured Issue reports from code snippets or error traces.
- `kovgit release`: Generates categorized Release Notes and Changelogs.
- `kovgit check`: Performs pre-commit sanity checks for debug prints, TODOs, or hardcoded secrets.
- `kovgit squash`: Combines multiple local commits into a single, clean commit message.
- `kovgit bump`: Recommends SemVer version bumps based on breaking changes.

## Dual Inference Engine

Kovgit is engineered to support all hardware configurations through a dual-engine approach:
1. Local Engine (Default): Automatically downloads the `kovgit-3b` model (GGUF format, approximately 1.9 GB) from Hugging Face and executes it entirely offline on your CPU.
2. Cloud API Engine: For low-end machines, Kovgit supports external APIs (such as Groq or Together AI). Users can provide their own API keys for fast, remote generation without downloading the model.

## Installation

*(Coming soon)*
```bash
cargo install kovgit
```

## Usage

```bash
# Stage your changes
git add .

# Generate a commit message interactively
kovgit commit

# Generate a commit message in French
kovgit commit --lang fr

# Use the Cloud API instead of the local model
kovgit commit --api
```

## Model and Dataset

* Model Repository: https://huggingface.co/fordimalanda/kovgit-3b

* Dataset Repository: https://huggingface.co/datasets/fordimalanda/kovgit-dataset

## Author

GitHub: https://github.com/fordimalanda

## License

This project is licensed under the Apache License 2.0.
