#!/usr/bin/env python3
"""
Test the tutorial video generator with CSGLite project
"""
import sys
import json
from pathlib import Path

# Add utils to path
sys.path.insert(0, str(Path(__file__).parent / 'utils'))

def test_quickstart():
    """Test quickstart tutorial generation"""
    print("=== Testing Quickstart Tutorial ===\n")

    # Mock test data
    test_config = {
        'repo': '~/csglite',
        'docs': '~/csglite/README.md',
        'output': '/tmp/test-quickstart.mp4',
        'lang': 'zh',
        'voice': 'openai'
    }

    print(f"Configuration:")
    print(json.dumps(test_config, indent=2))

    print("\nThis will:")
    print("1. Analyze CSGLite documentation and code")
    print("2. Plan a 2-3 minute quickstart tutorial")
    print("3. Record installation and first run")
    print("4. Generate Chinese narration")
    print("5. Compose final video")

    print("\nTo run the actual generation:")
    print("/tutorial-video-gen quickstart --repo ~/csglite")

def test_tts():
    """Test TTS configuration"""
    print("\n=== Testing TTS Setup ===\n")

    import os

    openai_key = os.environ.get('OPENAI_API_KEY')
    if openai_key:
        print("✓ OPENAI_API_KEY found")
    else:
        print("✗ OPENAI_API_KEY not set")
        print("  Add to .env file or export OPENAI_API_KEY=your_key")

    print("\nSupported TTS providers:")
    print("- OpenAI (recommended for Chinese)")
    print("- ElevenLabs (highest quality, requires API key)")
    print("- Azure Speech (requires Azure subscription)")

def test_ffmpeg():
    """Test FFmpeg availability"""
    print("\n=== Testing FFmpeg ===\n")

    import subprocess

    try:
        result = subprocess.run(
            ['ffmpeg', '-version'],
            capture_output=True,
            text=True,
            check=True
        )
        version = result.stdout.split('\n')[0]
        print(f"✓ FFmpeg found: {version}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("✗ FFmpeg not found")
        print("  Install: brew install ffmpeg (macOS)")
        print("          apt install ffmpeg (Linux)")
        return False

def test_playwright():
    """Test Playwright installation"""
    print("\n=== Testing Playwright ===\n")

    try:
        import playwright
        print(f"✓ Playwright installed")

        # Check if browsers are installed
        import subprocess
        result = subprocess.run(
            ['python3', '-m', 'playwright', '--version'],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            print(f"✓ Playwright version: {result.stdout.strip()}")
        else:
            print("⚠ Chromium may need installation")
            print("  Run: python3 -m playwright install chromium")

        return True
    except ImportError:
        print("✗ Playwright not installed")
        print("  Install: pip3 install playwright")
        return False

def main():
    """Run all tests"""
    print("Tutorial Video Generator - Test Suite\n")
    print("=" * 50)

    # Test system dependencies
    ffmpeg_ok = test_ffmpeg()
    playwright_ok = test_playwright()
    test_tts()

    print("\n" + "=" * 50)
    print("\n=== System Check Summary ===\n")

    if ffmpeg_ok and playwright_ok:
        print("✓ All required dependencies found")
        print("\nReady to generate videos!")
        print("\nNext: Configure API keys in .env file")
    else:
        print("✗ Some dependencies missing")
        print("\nRun: python utils/setup.py")

    # Show example usage
    test_quickstart()

    print("\n" + "=" * 50)

if __name__ == '__main__':
    main()
