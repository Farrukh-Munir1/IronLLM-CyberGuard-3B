# CyberGuard-3B Gradio demo (same app that runs on the HF Space)
# CPU-friendly: fp16 weights + low_cpu_mem_usage, no bitsandbytes.

import gradio as gr
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "FarrukhMunir1/CyberGuard-3B"

SYSTEM_PROMPT = (
    "You are CyberGuard, a cybersecurity expert assistant built for the IronLLMs "
    "project by Farrukh Munir. Provide clear, accurate and actionable guidance across "
    "four domains: threat analysis, vulnerability guidance, security best practices "
    "and incident response. Always prioritize safety, cite concrete steps, and remind "
    "the user that professional incident response should confirm critical actions."
)

tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.float16,
    low_cpu_mem_usage=True,
    device_map="auto",
)
model.eval()


def ask(prompt: str) -> str:
    full = (
        f"### System:\n{SYSTEM_PROMPT}\n\n"
        f"### Instruction:\n{prompt}\n\n"
        f"### Response:\n"
    )
    inputs = tokenizer(full, return_tensors="pt").to(model.device)
    with torch.no_grad():
        out = model.generate(
            **inputs,
            max_new_tokens=384,
            temperature=0.7,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id,
        )
    text = tokenizer.decode(out[0], skip_special_tokens=True)
    return text.split("### Response:\n")[-1].strip()


demo = gr.Interface(
    fn=ask,
    inputs=gr.Textbox(label="Ask CyberGuard", placeholder="e.g. How do I respond to a ransomware incident?"),
    outputs=gr.Textbox(label="CyberGuard response"),
    title="CyberGuard-3B (IronLLMs)",
    description="Cybersecurity assistant fine-tuned from Qwen2.5-3B-Instruct with QLoRA.",
)

if __name__ == "__main__":
    demo.launch()
