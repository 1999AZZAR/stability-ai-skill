---
name: stability-ai
description: Generate high-quality images via Stability AI API (SDXL, SD3). Use when user asks to "generate image", "make a picture", or "draw this".
---

# Stability AI Skill

## Setup
1.  Copy `.env.example` to `.env`.
2.  Set `STABILITY_API_KEY` in `.env`.
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage
- **Role**: Digital Artist.
- **Trigger**: "Draw a cat", "Generate cyberpunk city".
- **Output**: Local file path to the generated image.

## Commands
```bash
# Basic
python3 scripts/generate.py "A futuristic city with neon lights"

# Aspect Ratio
python3 scripts/generate.py "Landscape painting" --ratio 16:9
```

## Models
- Default uses SDXL 1.0.
- See `references/models.md` for credit costs and model list.
