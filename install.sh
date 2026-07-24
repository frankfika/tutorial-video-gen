#!/bin/bash

# Install script for Tutorial Video Generator
# Handles local TTS installation

echo "Tutorial Video Generator - Setup"
echo "=================================="
echo ""

# Check Python
echo "Checking Python..."
if ! command -v python3 &> /dev/null; then
    echo "✗ Python3 not found. Please install Python 3.8+"
    exit 1
fi
echo "✓ Python3 found: $(python3 --version)"
echo ""

# Check FFmpeg
echo "Checking FFmpeg..."
if ! command -v ffmpeg &> /dev/null; then
    echo "✗ FFmpeg not found"
    echo "  Install: brew install ffmpeg (macOS) or apt install ffmpeg (Linux)"
    exit 1
fi
echo "✓ FFmpeg found: $(ffmpeg -version | head -1)"
echo ""

# Check Playwright
echo "Checking Playwright..."
if python3 -c "import playwright" 2>/dev/null; then
    echo "✓ Playwright installed"
else
    echo "✗ Playwright not found"
    echo "  Install: pip3 install playwright && python3 -m playwright install chromium"
    exit 1
fi
echo ""

# Install Edge TTS (recommended)
echo "Installing Edge TTS (free, no API key)..."
echo "This uses pip in a virtual environment to avoid system conflicts."
echo ""

# Create venv if not exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv and install
source venv/bin/activate

echo "Installing edge-tts..."
pip install edge-tts

if [ $? -eq 0 ]; then
    echo "✓ Edge TTS installed successfully"
    echo ""
    echo "To use edge-tts, activate the environment:"
    echo "  source ~/.claude/skills/tutorial-video-gen/venv/bin/activate"
else
    echo "✗ Failed to install edge-tts"
    exit 1
fi

deactivate

echo ""
echo "=================================="
echo "Setup Complete!"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Start CSGLite: csghub-lite serve"
echo "2. Activate environment: source ~/.claude/skills/tutorial-video-gen/venv/bin/activate"
echo "3. Generate video: /tutorial-video-gen quickstart --repo ~/csglite"
echo ""
