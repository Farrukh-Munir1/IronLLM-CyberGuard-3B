# CyberGuard-3B Model Card

Cybersecurity assistant fine-tuned from **Qwen2.5-3B-Instruct** with **QLoRA (unsloth)** on a free Google Colab T4. Built for the **IronLLMs** project by **Farrukh Munir**.

- **HF Model repo:** https://huggingface.co/FarrukhMunir1/CyberGuard-3B
- **GitHub repo:** https://github.com/Farrukh-Munir1/IronLLM-CyberGuard-3B

No hosted demo Space (Hugging Face Spaces free tier is no longer available). Run the model locally with `notebooks/CyberGuard_Inference.ipynb` or `app/app.py`.

## Intended use

| Domain | Description |
|---|---|
| Threat Analysis | Explains and classifies attack vectors, malware behavior, phishing patterns |
| Vulnerability Guidance | CVE-style weakness explanations and remediation steps |
| Security Best Practices | Hardening checklists, patching, password and backup guidance |
| Incident Response | Containment / eradication / recovery playbooks |

## Prompt format

```
### System:
{system prompt}

### Instruction:
{user question}

### Response:
{model answer}
```

Extract the answer with `full.split("### Response:\n")[-1].strip()`.

## Recommended generation settings

```python
max_new_tokens = 384
temperature    = 0.7
do_sample      = True
pad_token_id   = tokenizer.eos_token_id
```

## Hardware notes

- Merged 16-bit weights (`load_in_4bit=False`) run fp16 on a T4.
- `app/app.py` can also run on CPU with `torch_dtype=torch.float16` and `low_cpu_mem_usage=True` (bitsandbytes is not available on CPU).
- `bos_token_id: None` warning from unsloth is harmless.

## Limitations

- 3B parameter model: answers are educational guidance, **not** a replacement for professional incident response.
- No GGUF / CPU quant build.

## Attribution

Base model: [Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) (Apache-2.0). Training framework: [unsloth](https://github.com/unslothai/unsloth).
