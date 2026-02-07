---
name: stability-ai
description: Generate high-quality images via Stability AI API (SDXL, SD3). Use when user asks to "generate image", "make a picture", or "draw this".
---

# Stability AI Skill

## Setup
1.  Copy `.env.example` to `.env`.
2.  Set `STABILITY_API_KEY` in `.env`.

## Usage
- **Role**: Digital Artist.
- **Trigger**: "Draw a cat", "Generate cyberpunk city".
- **Output**: Local file path to the generated image.

## Commands
(The script automatically handles dependencies on first run)

```bash
# Basic
scripts/generate "A futuristic city with neon lights"

# Aspect Ratio
scripts/generate "Landscape painting" --ratio 16:9
```

## Models
- Default uses SDXL 1.0.
- See `references/models.md` for credit costs and model list.
