# Contributing to KovGit

Thanks for your interest in KovGit. This document explains how the repository is organized and how to build, test, and contribute.

## Repository Layout

- `cli/` — Rust CLI source code
- `dataset/` — Python scripts used to build the training dataset
- `training/` — Colab notebook used to fine-tune the model
- `.github/workflows/` — CI and release automation

## Prerequisites

- Rust (stable) and Cargo
- Git
- Python 3.12 (only for dataset scripts)
- `llama.cpp` binaries (`llama-server`) in `PATH` to run the model locally

## Build and Test the CLI

```bash
cd cli
cargo build
cargo test
```

Run the CLI against a local server:

```bash
llama-server -m ./models/kovgit-3b/Qwen2.5-Coder-3B-Instruct.Q4_K_M.gguf \
  -t 4 -c 2048 --port 8080
```

Then, in any Git repository:

```bash
git add .
kovgit commit --lang fr --dry-run
```

## Working on the Dataset

```bash
cd dataset
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

Edit `LOCAL_REPOS` in `build_dataset.py` to point to local Git repositories you have cloned (for example `./repos/clap`). Then run:

```bash
python build_dataset.py
```

This generates `kovgit_train.jsonl`, which is intentionally ignored by Git. Upload it to the Hugging Face dataset repository instead.

## Working on the Model

The training notebook is `training/train_kovgit_colab.ipynb`. It uses Unsloth with LoRA on `Qwen/Qwen2.5-Coder-3B-Instruct` and exports a GGUF file.

Dataset format is ChatML with three roles:

- `system`: KovGit system prompt
- `user`: `[TASK: <COMMAND>] [LANG: <LANG>]` followed by Git context/diff
- `assistant`: the expected artifact only, with no conversational filler

Do not commit `.gguf`, `.bin`, `.safetensors`, or `.jsonl` files to GitHub. Models go to Hugging Face, and datasets go to the Hugging Face dataset repository.

## Code Style

- Rust: run `cargo fmt` and `cargo clippy` before opening a PR.
- Python: keep `build_dataset.py` compatible with Python 3.12 and standard library only where possible.
- Commits in this repository should use Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `ci:`).

## Pull Requests

Please keep PRs focused and small. A good PR:

- explains what problem it solves
- lists how it was tested
- does not include generated model or dataset files

## License

By contributing, you agree that your contributions are licensed under the Apache License 2.0.
