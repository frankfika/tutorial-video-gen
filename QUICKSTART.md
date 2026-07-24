# Quick Start Guide - Tutorial Video Generator

## ⚡ Generate Your First Video in 3 Steps

### Step 1: Verify Setup
```bash
# Run the test suite
python3 ~/.claude/skills/tutorial-video-gen/test.py
```

Expected output:
```
✓ FFmpeg found
✓ Playwright installed
✓ OPENAI_API_KEY found
✓ All required dependencies found
```

### Step 2: Choose a Scenario

**For CSGLite (Quickstart Tutorial):**
```bash
/tutorial-video-gen quickstart --repo ~/csglite
```

**For CSGLite (Feature Tour):**
```bash
/tutorial-video-gen feature-tour --url http://localhost:11435 --repo ~/csglite
```

**For CSGLite (Developer Guide):**
```bash
/tutorial-video-gen developer --repo ~/csglite --focus "REST API"
```

### Step 3: Get Your Video
The workflow will output something like:
```
Generated CSGLite 快速上手指南 tutorial video:
- 6 steps demonstrated
- 145 seconds total
- Output: ./tutorial-quickstart-1720000000.mp4
```

## 🎬 What Happens Behind the Scenes

### Phase 1: Analysis (30s - 1min)
```
AI Agent → Read README.md
         → Scan code structure
         → Extract features and workflows
         → Understand installation process
```

### Phase 2: Planning (1-2min)
```
AI Agent → Generate tutorial script
         → Plan 6-8 demonstration steps
         → Write narration for each step
         → Calculate timing and pacing
```

### Phase 3: Recording (2-3min)
```
Playwright → Launch browser/terminal
           → Execute commands
           → Click through UI
           → Record video clips
           → Add visual highlights
```

### Phase 4: Narration (1-2min)
```
AI Agent → Polish narration text
         → Generate natural Chinese/English
OpenAI TTS → Convert text to speech
           → Create audio files
           → Sync with video timing
```

### Phase 5: Composition (1-2min)
```
FFmpeg → Concatenate video clips
       → Overlay audio narration
       → Add title cards
       → Burn subtitles
       → Export final MP4
```

**Total Time: ~6-10 minutes**

## 🎯 Real Example Output

### Input
```bash
/tutorial-video-gen quickstart --repo ~/csglite --lang zh
```

### Output Video Structure
```
0:00 - 0:05   Title Card: "CSGLite 快速上手指南"
0:05 - 0:20   Step 1: Installation command
0:20 - 0:50   Step 2: First model run
0:50 - 1:10   Step 3: Chat interaction
1:10 - 1:35   Step 4: Web UI overview
1:35 - 1:55   Step 5: Model library
1:55 - 2:10   Step 6: Check status
2:10 - 2:20   Outro: Next steps
```

### Video Features
- 🎬 1920x1080 Full HD
- 🎙️ Natural Chinese narration
- 🔴 Red circle highlights on clicks
- ⌨️ Smooth typing animations
- 🎨 Professional title cards
- 📝 Optional subtitles
- 📦 ~45 MB file size

## 📊 All Available Options

### Global Options
```bash
--repo <path>          # Project directory (default: current)
--docs <path>          # Documentation path (default: README.md)
--output <path>        # Output video path (auto-generated)
--lang <code>          # zh (Chinese) or en (English)
--voice <provider>     # openai, elevenlabs, azure
```

### Quickstart Scenario
```bash
/tutorial-video-gen quickstart \
  --repo ~/my-project \
  --docs ~/my-project/docs/getting-started.md \
  --lang en \
  --output ~/Videos/my-project-quickstart.mp4
```

### Feature Tour Scenario
```bash
/tutorial-video-gen feature-tour \
  --url http://localhost:3000 \
  --repo ~/my-app \
  --duration 6 \
  --lang zh
```

### Developer Scenario
```bash
/tutorial-video-gen developer \
  --repo ~/my-sdk \
  --api-docs ~/my-sdk/docs/api \
  --focus "Authentication" \
  --lang en
```

## 🔧 Troubleshooting

### "OPENAI_API_KEY not found"
```bash
# Add to your shell profile
export OPENAI_API_KEY="sk-..."

# Or create .env file
cd ~/.claude/skills/tutorial-video-gen
cp .env.template .env
# Edit .env and add your key
```

### "FFmpeg not found"
```bash
# macOS
brew install ffmpeg

# Linux
sudo apt install ffmpeg
```

### "Playwright browser not installed"
```bash
python3 -m playwright install chromium
```

### Web UI not accessible
```bash
# Start CSGLite server first
cd ~/csglite
csghub-lite serve

# Then generate tour
/tutorial-video-gen feature-tour --url http://localhost:11435
```

## 🎨 Customization

### Change Narration Style
Edit `~/.claude/skills/tutorial-video-gen/templates/narration-styles.json`

Choose from:
- **casual** - Friendly, conversational (我们、咱们)
- **formal** - Professional, structured (我们将、接下来)
- **technical** - Expert-level, precise terminology
- **beginner** - Encouraging, slow-paced

### Change Video Quality
Edit the workflow `.js` file and modify:
```javascript
// Higher quality (larger file)
'-crf', '18',  // Default is 23

// Lower quality (smaller file)
'-crf', '28',

// Different resolution
viewport: { width: 2560, height: 1440 }  // 2K instead of 1080p
```

### Change Voice
```bash
# OpenAI voices
--voice alloy    # Neutral
--voice echo     # Male
--voice fable    # British accent
--voice onyx     # Deep voice
--voice nova     # Female
--voice shimmer  # Warm

# For Chinese, 'alloy' is recommended
```

## 📝 Tips for Best Results

### 1. Documentation Quality
- Ensure README.md is up-to-date
- Include clear installation instructions
- Add a "Quick Start" section
- Provide example commands

### 2. Application State
- For web apps: start the server first
- For CLI tools: ensure they're in PATH
- Close unnecessary windows/apps
- Use a clean terminal theme

### 3. Timing
- Quickstart: 2-3 minutes (beginner friendly)
- Feature tour: 5-8 minutes (comprehensive)
- Developer: 5-10 minutes (technical depth)

### 4. Language
- Chinese (zh): Best with OpenAI TTS
- English (en): Try 'nova' or 'onyx' voices
- Keep narration conversational, not robotic

## 🚀 Advanced Usage

### Generate Multiple Languages
```bash
# Chinese version
/tutorial-video-gen quickstart --repo ~/app --lang zh --output app-zh.mp4

# English version
/tutorial-video-gen quickstart --repo ~/app --lang en --output app-en.mp4
```

### Custom Scenario
Create your own workflow in `workflows/custom-tutorial.js` following the same pattern.

### Batch Generation
```bash
# Generate all scenarios for a project
for scenario in quickstart feature-tour developer; do
  /tutorial-video-gen $scenario --repo ~/my-project --lang zh
done
```

## 📞 Support

### Check System Status
```bash
python3 ~/.claude/skills/tutorial-video-gen/test.py
```

### Run Example
```bash
python3 ~/.claude/skills/tutorial-video-gen/examples/csglite_quickstart_example.py
```

### Full Documentation
```bash
cat ~/.claude/skills/tutorial-video-gen/README.md
```

## ✅ Quick Checklist

Before generating your first video:
- [ ] FFmpeg installed and working
- [ ] Playwright installed
- [ ] OpenAI API key configured
- [ ] Project repository accessible
- [ ] Documentation up-to-date
- [ ] (For web apps) Server running
- [ ] Enough disk space (~100-200 MB per video)

## 🎉 Ready to Generate!

**For CSGLite:**
```bash
/tutorial-video-gen quickstart --repo ~/csglite --lang zh
```

**Your video will be ready in ~6-10 minutes!**
