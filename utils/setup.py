"""
Setup script for tutorial video generator dependencies
"""
import subprocess
import sys
import os
from pathlib import Path

def check_command(cmd: str) -> bool:
    """Check if a command exists"""
    try:
        subprocess.run([cmd, '--version'], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def install_python_deps():
    """Install Python dependencies"""
    print("Installing Python dependencies...")
    deps = [
        'openai>=1.0.0',
        'playwright>=1.40.0',
        'azure-cognitiveservices-speech',
        'requests'
    ]

    for dep in deps:
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'install', dep], check=True)
            print(f"✓ Installed {dep}")
        except subprocess.CalledProcessError:
            print(f"✗ Failed to install {dep}")

def install_playwright_browsers():
    """Install Playwright browsers"""
    print("\nInstalling Playwright browsers...")
    try:
        subprocess.run([sys.executable, '-m', 'playwright', 'install', 'chromium'], check=True)
        print("✓ Playwright chromium installed")
    except subprocess.CalledProcessError:
        print("✗ Failed to install Playwright browsers")

def check_system_deps():
    """Check system dependencies"""
    print("\nChecking system dependencies...")

    deps = {
        'ffmpeg': 'brew install ffmpeg (macOS) or apt install ffmpeg (Linux)',
        'ffprobe': 'Included with ffmpeg',
        'asciinema': 'brew install asciinema or pip install asciinema',
        'agg': 'cargo install agg or download from https://github.com/asciinema/agg'
    }

    for cmd, install_hint in deps.items():
        if check_command(cmd):
            print(f"✓ {cmd} found")
        else:
            print(f"✗ {cmd} not found")
            print(f"  Install: {install_hint}")

def setup_env_template():
    """Create environment variable template"""
    print("\nCreating .env.template...")
    env_template = """# TTS Provider API Keys
OPENAI_API_KEY=your_openai_key_here
ELEVENLABS_API_KEY=your_elevenlabs_key_here (optional)
AZURE_SPEECH_KEY=your_azure_key_here (optional)
AZURE_SPEECH_REGION=eastus (optional)

# Default settings
DEFAULT_TTS_PROVIDER=openai
DEFAULT_LANGUAGE=zh
DEFAULT_VOICE=alloy
"""

    template_path = Path(__file__).parent.parent / '.env.template'
    with open(template_path, 'w') as f:
        f.write(env_template)

    print(f"✓ Created {template_path}")
    print("  Copy to .env and add your API keys")

def main():
    """Run setup"""
    print("=== Tutorial Video Generator Setup ===\n")

    install_python_deps()
    install_playwright_browsers()
    check_system_deps()
    setup_env_template()

    print("\n=== Setup Complete ===")
    print("\nNext steps:")
    print("1. Copy .env.template to .env and add your API keys")
    print("2. Ensure ffmpeg and asciinema are installed")
    print("3. Run: /tutorial-video-gen quickstart --repo ~/your-project")

if __name__ == '__main__':
    main()
