# KovGit Roadmap

This roadmap tracks the real state of the project. It is updated as versions are released.

## v0.1.0 - MVP (current)

- [x] Rust CLI skeleton in `cli/`
- [x] `kovgit commit` command
- [x] Reads staged (`git diff --cached`) or unstaged (`git diff`) changes
- [x] Calls a local `llama-server` (OpenAI-compatible API on port 8080)
- [x] `--dry-run` and `--lang <FR|EN|ES|PT>` flags
- [x] Interactive confirmation before running `git commit`
- [x] Dataset v1: 2,700 ChatML samples extracted from 11 repositories
- [x] Model v1: Qwen2.5-Coder-3B-Instruct + LoRA, exported as GGUF Q4_K_M
- [x] Model published on Hugging Face (`fordimalanda/kovgit-3b`)
- [x] Dataset published on Hugging Face (`fordimalanda/kovgit-dataset`)

### Known limitations (v0.1.0)

- The dataset generator (`dataset/build_dataset.py`) currently produces only
  `COMMIT`, `CHECK` and `SQUASH` samples. `PR`, `ISSUE`, `RELEASE`, `BUMP` and
  `SPLIT` are described in the README but are not generated yet.
- Model v1 was trained for only 120 steps on ~2,700 samples. Most samples are in
  English, so `[LANG: FR]` is not always respected. A balanced multilingual
  dataset is planned for v0.2/v0.3.
- Conventional Commit prefixes (`feat:`, `fix:`, `chore:`) are not enforced by
  the model yet.
- The CLI only implements `commit`. It requires `llama-server` to be started
  manually on port 8080.
- No automatic model download and no cloud API fallback yet.

## v0.2.0 - Dataset v2 and first extra commands

- [ ] Fix `dataset/build_dataset.py` (`copy.deepcopy`, balanced FR/EN/ES/PT)
- [ ] Generate all eight tasks: `COMMIT`, `SPLIT`, `PR`, `ISSUE`, `RELEASE`,
      `CHECK`, `SQUASH`, `BUMP`
- [ ] Enforce Conventional Commits in generated targets
- [ ] Retrain and publish model v2 (more steps, better multilingual balance)
- [ ] Implement `kovgit check` and `kovgit squash` (already covered by model v1)
- [ ] Add `kovgit config` for server URL, model path and default language
- [ ] Add unit tests for `git.rs`, `engine.rs` and `commands/commit.rs`

## v0.3.0 - Full command set

- [ ] Implement `kovgit pr`, `kovgit issue`, `kovgit release`
- [ ] Implement `kovgit split` and `kovgit bump`
- [ ] Handle very large diffs (truncation strategy)

## v0.4.0 - Dual Engine

- [ ] Cloud API fallback (`--api`) using OpenAI-compatible endpoints
- [ ] `kovgit doctor` to verify `llama-server`, model file and port
- [ ] Optional automatic model download from Hugging Face

## v1.0.0 - Stable release

- [ ] Cross-platform release binaries via GitHub Actions
- [ ] Documentation and usage examples for all commands
- [ ] Stable CLI and configuration format