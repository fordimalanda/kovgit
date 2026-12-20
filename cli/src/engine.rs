use anyhow::{Context, Result};
use reqwest::blocking::Client;
use serde::{Deserialize, Serialize};
use std::time::Duration;

const SYSTEM_PROMPT: &str = "You are Kovgit, a specialized Git intelligence engine. Analyze the provided Git context and diff, and output ONLY the exact requested artifact without conversational filler. You MUST write the output in the language specified by the [LANG: XX] tag.";
const LOCAL_URL: &str = "http://127.0.0.1:8080/v1/chat/completions";

#[derive(Serialize)]
struct ChatMessage {
    role: String,
    content: String,
}

#[derive(Serialize)]
struct ChatRequest {
    model: String,
    messages: Vec<ChatMessage>,
    temperature: f32,
    max_tokens: u32,
}

#[derive(Deserialize)]
struct ChatResponse {
    choices: Vec<Choice>,
}

#[derive(Deserialize)]
struct Choice {
    message: ChatMessageOut,
}

#[derive(Deserialize)]
struct ChatMessageOut {
    content: String,
}

pub fn generate(task: &str, lang: &str, repo: &str, diff: &str) -> Result<String> {
    let user_prompt = format!(
        "[TASK: {}] [LANG: {}]\nRepo: {}\nDiff:\n```diff\n{}\n```",
        task.to_uppercase(),
        lang.to_uppercase(),
        repo,
        diff
    );

    let req = ChatRequest {
        model: "kovgit-3b".to_string(),
        messages: vec![
            ChatMessage {
                role: "system".to_string(),
                content: SYSTEM_PROMPT.to_string(),
            },
            ChatMessage {
                role: "user".to_string(),
                content: user_prompt,
            },
        ],
        temperature: 0.2,
        max_tokens: 128,
    };

    let client = Client::builder()
        .timeout(Duration::from_secs(180))
        .build()?;

    let resp = client
        .post(LOCAL_URL)
        .json(&req)
        .send()
        .context(
            "Impossible de joindre llama-server sur http://127.0.0.1:8080. \
             Lance-le dans un autre terminal : \
             llama-server -m \"D:\\kovgit\\kovgit-3b\\model\\Qwen2.5-Coder-3B-Instruct.Q4_K_M.gguf\" -t 4 -c 2048 --port 8080",
        )?
        .error_for_status()?
        .json::<ChatResponse>()?;

    let content = resp
        .choices
        .first()
        .map(|c| c.message.content.trim().to_string())
        .unwrap_or_default();

    if content.is_empty() {
        anyhow::bail!("Le modèle a renvoyé une réponse vide.");
    }
    Ok(content)
}