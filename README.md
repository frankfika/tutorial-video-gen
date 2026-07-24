# Tutorial Video Generator

A comprehensive skill for automatically generating professional tutorial videos from documentation and code.

## Quick Start

```bash
# Generate a quickstart tutorial for CSGLite
/tutorial-video-gen quickstart --repo ~/csglite

# Generate a feature tour
/tutorial-video-gen feature-tour --url http://localhost:11435 --duration 6

# Generate developer integration guide
/tutorial-video-gen developer --repo ~/csglite --focus "REST API"
```

## Setup

### 1. Install Dependencies

```bash
cd ~/.claude/skills/tutorial-video-gen
python utils/setup.py
```

This installs:
- Python packages (openai, playwright, azure-cognitiveservices-speech)
- Playwright browsers
- Checks for system dependencies (ffmpeg, asciinema)

### 2. Configure API Keys

```bash
cp .env.template .env
# Edit .env and add your API keys
```

Required:
- `OPENAI_API_KEY` - For TTS (or use alternatives)

Optional:
- `ELEVENLABS_API_KEY` - For higher quality TTS
- `AZURE_SPEECH_KEY` - For Azure TTS

### 3. System Dependencies

**macOS:**
```bash
brew install ffmpeg asciinema
cargo install agg  # or download binary
```

**Linux:**
```bash
sudo apt install ffmpeg asciinema
# Install agg from GitHub releases
```

## Scenarios

### 1. Quickstart (2-3 min)
Perfect for first-time users:
- Installation steps
- Basic configuration
- First complete example

```bash
/tutorial-video-gen quickstart --repo ~/my-app --docs ~/my-app/README.md
```

### 2. Feature Tour (5-8 min)
Comprehensive overview:
- All main features
- UI navigation
- Common workflows

```bash
/tutorial-video-gen feature-tour --url http://localhost:3000 --duration 6
```

### 3. Developer Guide (5-10 min)
Technical integration:
- API documentation
- Code examples
- Integration patterns

```bash
/tutorial-video-gen developer --api-docs ./docs/api --focus "Authentication"
```

### 4. Troubleshooting (3-5 min)
Problem-solving guide:
- Common errors
- Solutions
- Best practices

```bash
/tutorial-video-gen troubleshooting --focus "installation issues"
```

### 5. Comparison (2-4 min)
Before/after demonstration:
- Problem statement
- Solution with tool
- Results

```bash
/tutorial-video-gen comparison --theme "productivity improvement"
```

## Options

### Common Options
- `--repo <path>` - Project repository path (default: current directory)
- `--docs <path>` - Documentation path (default: README.md)
- `--output <path>` - Output video path (default: auto-generated)
- `--lang <code>` - Language: zh (Chinese), en (English)
- `--voice <provider>` - TTS provider: openai, elevenlabs, azure

### Scenario-Specific
- `--url <url>` - Web application URL (for feature-tour)
- `--duration <minutes>` - Target duration (for feature-tour)
- `--focus <topic>` - Focus on specific feature/topic
- `--api-docs <path>` - API documentation path (for developer)

## Examples

### CSGLite Quickstart Tutorial
```bash
/tutorial-video-gen quickstart \
  --repo ~/csglite \
  --docs ~/csglite/README.md \
  --lang zh \
  --output ~/Videos/csglite-quickstart.mp4
```

### Web App Feature Tour
```bash
/tutorial-video-gen feature-tour \
  --url http://localhost:11435 \
  --repo ~/csglite \
  --duration 5 \
  --lang zh
```

### API Integration Guide
```bash
/tutorial-video-gen developer \
  --repo ~/my-sdk \
  --api-docs ~/my-sdk/docs/api \
  --focus "REST API" \
  --lang en
```

## How It Works

### Phase 1: Analysis
- AI reads documentation and code
- Extracts features, workflows, API endpoints
- Understands project structure

### Phase 2: Planning
- Generates step-by-step script
- Prioritizes important features
- Calculates timing and pacing

### Phase 3: Recording
- Uses Playwright for browser automation
- Records terminal sessions with asciinema
- Captures real application usage
- Adds visual highlights (click circles, hovers)

### Phase 4: Narration
- AI generates natural explanations
- Converts to speech with TTS
- Synchronizes with video timing
- Adds proper pacing and transitions

### Phase 5: Composition
- FFmpeg combines all elements
- Adds title cards and transitions
- Burns in subtitles (optional)
- Creates chapter markers
- Exports high-quality MP4

## Output

Each video includes:
- **Title card** - Professional intro with project name
- **Synchronized narration** - Natural voice explaining each step
- **Visual highlights** - Red circles showing clicks, hovers
- **Subtitles** - Optional text overlay
- **Chapter markers** - For easy navigation
- **High quality** - 1080p, H.264, 30fps

## Customization

### Narration Style
Edit `templates/narration-styles.json` to customize:
- Tone (formal, casual, technical, beginner)
- Pace (slow, moderate, fast)
- Vocabulary (simple, technical)
- Pronouns and phrasing

### Video Settings
Modify workflow scripts to change:
- Resolution (default 1920x1080)
- Frame rate (default 30fps)
- Bitrate and quality
- Transition effects
- Highlight colors

### TTS Voices
Configure in .env or per-command:
- OpenAI: alloy, echo, fable, onyx, nova, shimmer
- ElevenLabs: Custom voice IDs
- Azure: Neural voices per language

## Troubleshooting

### FFmpeg not found
```bash
# macOS
brew install ffmpeg

# Linux
sudo apt install ffmpeg
```

### Playwright errors
```bash
python -m playwright install chromium
```

### TTS API errors
- Check API key in .env
- Verify account has credits
- Try alternative provider

### Video quality issues
- Increase resolution in workflow script
- Adjust CRF value (lower = higher quality)
- Use slower preset for better compression

## Architecture

```
tutorial-video-gen/
├── skill.md                    # This file
├── workflows/
│   ├── quickstart-tutorial.js  # Quickstart scenario
│   ├── feature-tour-tutorial.js # Feature tour scenario
│   └── developer-tutorial.js   # Developer guide scenario
├── utils/
│   ├── video_utils.py          # FFmpeg, TTS helpers
│   ├── recording_utils.py      # Playwright, asciinema helpers
│   └── setup.py                # Dependency installation
├── templates/
│   └── narration-styles.json   # Narration style presets
└── .env.template               # Environment variables template
```

## Roadmap

- [ ] More scenarios (comparison, troubleshooting)
- [ ] Custom branding (logos, colors)
- [ ] Multi-language support (auto-translate)
- [ ] Interactive chapter selection
- [ ] Automated YouTube upload
- [ ] Voice cloning integration
- [ ] Real-time preview during generation

## Credits

Built with:
- [Playwright](https://playwright.dev) - Browser automation
- [FFmpeg](https://ffmpeg.org) - Video processing
- [OpenAI TTS](https://platform.openai.com/docs/guides/text-to-speech) - Text-to-speech
- [asciinema](https://asciinema.org) - Terminal recording
- [agg](https://github.com/asciinema/agg) - Terminal to video conversion
