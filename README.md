# IronLLM — CyberGuard-3B 🛡️

**CyberGuard-3B** is a cybersecurity-specialized assistant fine-tuned from **Qwen2.5-3B-Instruct** using **QLoRA (unsloth)** on a **free Google Colab T4 GPU**. Built for the **IronLLMs** project by **Farrukh Munir**.

It covers 4 domains:

| Domain | Example capability |
|---|---|
| Threat Analysis | Classifies and explains attack vectors, malware behavior, phishing patterns |
| Vulnerability Guidance | Explains CVE-style weaknesses, remediation steps, CVSS context |
| Security Best Practices | Hardening checklists, password/patching/backup guidance |
| Incident Response | Step-by-step containment, eradication, recovery playbooks |

## 🔗 Model

- **Model (weights):** https://huggingface.co/FarrukhMunir1/CyberGuard-3B

No hosted demo Space — run the model yourself with the notebooks below or `app/app.py` (local Gradio demo).

## 📓 Notebooks

| Notebook | Purpose | Open in Colab |
|---|---|---|
| `notebooks/CyberGuard_Training.ipynb` | QLoRA training on Colab T4 (unsloth, 4-bit Qwen2.5-3B-Instruct) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Farrukh-Munir1/IronLLM-CyberGuard-3B/blob/main/notebooks/CyberGuard_Training.ipynb) |
| `notebooks/CyberGuard_Inference.ipynb` | Load merged 16-bit model and run chat inference on T4 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Farrukh-Munir1/IronLLM-CyberGuard-3B/blob/main/notebooks/CyberGuard_Inference.ipynb) |
| `notebooks/CyberGuard_HF_Upload.ipynb` | Self-contained: HF `notebook_login()` in cell 1, then create repo + upload model & model card | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Farrukh-Munir1/IronLLM-CyberGuard-3B/blob/main/notebooks/CyberGuard_HF_Upload.ipynb) |

Each notebook embeds the same `SYSTEM_PROMPT` (single source of truth) with the IronLLMs project identity.

## 🗣 Prompt template

```
### System:
{system prompt}

### Instruction:
{user question}

### Response:
{model answer}
```

## ⚙️ Inference settings

```python
max_new_tokens = 384
temperature    = 0.7
do_sample      = True
pad_token_id   = tokenizer.eos_token_id
```

Response extraction: `full.split("### Response:\n")[-1].strip()`

## 🏗 Repo layout

```
├── README.md
├── requirements.txt
├── MODEL_CARD.md
├── app/app.py                  # Local Gradio demo
├── notebooks/
│   ├── CyberGuard_Training.ipynb
│   ├── CyberGuard_Inference.ipynb
│   └── CyberGuard_HF_Upload.ipynb
└── LICENSE
```

## 🚀 Quick start

1. Click any **Open in Colab** button above (select a **T4 GPU** runtime for training and inference).
2. For training: run `CyberGuard_Training.ipynb` top to bottom.
3. For inference: run `CyberGuard_Inference.ipynb` and chat with the model.
4. For a local web demo: `pip install gradio` then `python app/app.py` (no paid Space needed).
5. To publish: run `CyberGuard_HF_Upload.ipynb` — it logs into Hugging Face in its **first cell** (`notebook_login()`), creates the model repo with `create_repo(exist_ok=True)`, and uploads everything.

## 📄 License

Apache-2.0 (inherits Qwen2.5 licensing terms for the base model).
