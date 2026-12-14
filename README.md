# AI Short Video Prompt Kit

Open-source prompt kit and ledger tools for AI short-video creators.

## Features
- Original vertical-video prompt templates (9:16)
- Used-prompt ledger to avoid repeats
- Copy checker: 20 characters + exactly 4 tags

## Usage
```bash
python3 prompt_kit.py check "雪落在屋顶上。 #大雪 #冬日 #雪景 #治愈"
python3 prompt_kit.py draw prompts.json --ledger used.json
```

MIT License.
