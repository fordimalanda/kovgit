# KovGit

KovGit is a specialized Git intelligence engine and CLI tool powered by a fine-tuned 3B language model. It analyzes code diffs to generate standardized Git artifacts directly from the command line.

## Status (v0.1.0 — MVP)

The first working milestone is complete:

- Local inference through `llama-server` (OpenAI-compatible HTTP API)
- Rust CLI (`cli/`) with `kovgit commit`
- Reads staged (`git diff --cached`) or unstaged (`git diff`) changes
- Generates a commit message and asks for confirmation before running `git commit`
- Support for `--dry-run` and `--lang` (`FR`, `EN`, `ES`, `PT`) flags

Planned for upcoming releases: `split`, `pr`, `issue`, `release`, `check`, `squash`, `bump`, cloud API fallback, and automatic model download.

## Architecture

KovGit is designed around a Dual Inference Engine:

1. **Local Engine (implemented)** — Runs the fine-tuned `kovgit-3b` GGUF model locally through `llama.cpp` (`llama-server`).
2. **Cloud API Engine (planned)** — Optional OpenAI-compatible remote APIs (Groq, Together, etc.) for resource-constrained machines.

## Prerequisites

- [Rust](https://rustup.rs) (stable toolchain)
- [Git](https://git-scm.com)
- `llama.cpp` binaries (`llama-server`) available in `PATH`
- The fine-tuned `kovgit-3b` GGUF model from [Hugging Face](https://huggingface.co/fordimalanda/kovgit-3b)

## Installation

### 1. Build the CLI

```bash
git clone https://github.com/fordimalanda/kovgit.git
cd kovgit/cli
cargo build --release
```

Optionally install the binary into your Cargo `PATH`:

```bash
cargo install --path .
```

### 2. Download the model

```bash
hf download fordimalanda/kovgit-3b --local-dir ./models/kovgit-3b
```

The GGUF file is typically named:

```text
./models/kovgit-3b/Qwen2.5-Coder-3B-Instruct.Q4_K_M.gguf
```

## Quick Start

### 1. Start the local model server

On Linux / macOS:

```bash
llama-server \
  -m ./models/kovgit-3b/Qwen2.5-Coder-3B-Instruct.Q4_K_M.gguf \
  -t 4 -c 2048 --port 8080
```

On Windows PowerShell:

```powershell
llama-server -m .\models\kovgit-3b\Qwen2.5-Coder-3B-Instruct.Q4_K_M.gguf -t 4 -c 2048 --port 8080
```

Keep this terminal open. The server exposes `http://127.0.0.1:8080/v1/chat/completions`.

### 2. Use KovGit in any Git repository

```bash
git add .
kovgit commit --lang fr --dry-run
```

Without `--dry-run`, KovGit prompts for confirmation and runs:

```bash
git commit -m "<generated message>"
```

## CLI Usage

### `kovgit commit`

```text
kovgit commit [--lang <FR|EN|ES|PT>] [--dry-run]
```

- `--lang` — Output language (default: `FR`)
- `--dry-run` — Print the proposed commit message without creating a commit

Example:

```bash
kovgit commit --lang fr
```

## Model and Dataset

- **Model:** [fordimalanda/kovgit-3b](https://huggingface.co/fordimalanda/kovgit-3b)
- **Dataset:** [fordimalanda/kovgit-dataset](https://huggingface.co/datasets/fordimalanda/kovgit-dataset)

## Repository Structure

```text
kovgit/
├── .github/workflows/   # CI/CD
├── cli/                 # Rust CLI source
│   ├── src/
│   │   ├── main.rs
│   │   ├── git.rs
│   │   ├── engine.rs
│   │   └── commands/
│   │       ├── mod.rs
│   │       └── commit.rs
│   └── Cargo.toml
├── dataset/             # Dataset builder scripts (excludes generated JSONL)
│   ├── build_dataset.py
│   └── requirements.txt
├── training/            # Colab training notebook (Unsloth LoRA + GGUF)
│   └── train_kovgit_colab.ipynb
├── LICENSE
└── README.md
```

## Roadmap

- **v0.2:** Implement `check`, `squash`, and `bump`
- **v0.3:** Implement `pr`, `issue`, `release`, and `split`
- **v0.4:** Cloud API engine (`--api`) and `kovgit config`
- **v1.0:** Balanced multilingual dataset (`FR`/`EN`/`ES`/`PT`), strict Conventional Commits enforcement, and CI/CD release binaries

## License

Apache License 2.0.

## Author

Fordi Malanda — [github.com/fordimalanda](https://github.com/fordimalanda)
