---
name: moark-ocr
description: Perform Optical Character Recognition (OCR) to extract and recognize text from images.
metadata:
  {
    "openclaw":
      {
        "emoji":"📷",
        "requires": { "env": ["GITEEAI_API_KEY"]},
        "primaryEnv": "GITEEAI_API_KEY"
      }
  }
---

# OCR

```bash
python {baseDir}/scripts/perform_ocr.py --image /path/to/image.jpg --prompt "用户需求" --api-key YOUR_API_KEY
```

解析输出中 `OCR_RESULT:` 开头的行并展示结果，附带简短摘要。无 `GITEEAI_API_KEY` 时提示用户提供 `--api-key`。