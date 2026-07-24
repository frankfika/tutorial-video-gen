# Tutorial Video Generator

Generate professional tutorial videos automatically by analyzing documentation and code, then operating the application while recording.

## Usage

```bash
/tutorial-video-gen [scenario] [options]
```

## Scenarios

### 1. quickstart
Generate a "Getting Started" tutorial (2-3 minutes):
- Installation
- Basic configuration  
- First complete example

**Example:**
```bash
/tutorial-video-gen quickstart --repo ~/my-app
```

### 2. feature-tour
Comprehensive feature walkthrough (5-8 minutes):
- Main features
- UI navigation
- Common workflows

**Example:**
```bash
/tutorial-video-gen feature-tour --url http://localhost:3000
```

### 3. troubleshooting
Problem-solving guide (3-5 minutes):
- Common errors
- Solutions and fixes
- Best practices

**Example:**
```bash
/tutorial-video-gen troubleshooting --focus "authentication"
```

### 4. developer
Developer integration tutorial (5-10 minutes):
- API usage
- Code examples
- Integration patterns

**Example:**
```bash
/tutorial-video-gen developer --api-docs ./docs/api
```

### 5. comparison
Before/after or feature comparison (2-4 minutes):
- Problem demonstration
- Solution with the tool
- Results comparison

**Example:**
```bash
/tutorial-video-gen comparison --theme "productivity boost"
```

## Options

- `--repo <path>` - Project repository path (default: current directory)
- `--url <url>` - Application URL (for web apps)
- `--docs <path>` - Documentation path (default: README.md)
- `--output <path>` - Output video path (default: ./tutorial-{scenario}-{timestamp}.mp4)
- `--voice <provider>` - TTS provider: openai, elevenlabs, azure (default: openai)
- `--lang <code>` - Narration language: zh, en (default: zh)
- `--duration <minutes>` - Target duration in minutes
- `--focus <topic>` - Focus on specific topic/feature

## How It Works

1. **Analysis Phase** - AI reads documentation and code to understand features
2. **Planning Phase** - Generates step-by-step operation script
3. **Recording Phase** - Uses Playwright to operate the app and record video
4. **Narration Phase** - Generates natural language explanations and converts to speech
5. **Composition Phase** - Combines video, audio, highlights, and captions using FFmpeg

## Requirements

- Node.js 18+ (for Playwright)
- FFmpeg (for video processing)
- Python 3.8+ (for TTS)
- OpenAI API key or other TTS provider credentials

## Output

- High-quality MP4 video
- Synchronized narration
- Highlighted click points
- Subtitles (optional)
- Chapter markers

## Examples

### Generate quickstart for CSGLite
```bash
/tutorial-video-gen quickstart --repo ~/csglite --docs ~/csglite/README.md
```

### Web app feature tour
```bash
/tutorial-video-gen feature-tour --url http://localhost:11435 --duration 5
```

### API integration tutorial
```bash
/tutorial-video-gen developer --repo ~/my-sdk --focus "REST API"
```

## Advanced

### Custom narration style
Edit `scenarios/{scenario}/narration-template.json` to customize:
- Tone (formal, casual, technical)
- Pace (slow, normal, fast)
- Terminology preferences

### Multi-language support
Generate videos in multiple languages:
```bash
/tutorial-video-gen quickstart --lang en --output tutorial-en.mp4
/tutorial-video-gen quickstart --lang zh --output tutorial-zh.mp4
```
