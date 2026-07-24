"""
Local TTS providers - no API keys required
"""
import subprocess
import os
from pathlib import Path
from typing import Dict, Optional

class LocalTTSProvider:
    """Base class for local TTS providers"""

    def generate(self, text: str, output_path: str, language: str = 'zh') -> Dict:
        raise NotImplementedError


class PiperTTS(LocalTTSProvider):
    """
    Piper - Fast, local neural TTS
    https://github.com/rhasspy/piper
    Install: pip install piper-tts
    """

    def __init__(self, model_path: Optional[str] = None):
        self.model_path = model_path or self._get_default_model()

    def _get_default_model(self) -> str:
        """Get default model path"""
        # Check common locations
        home = Path.home()
        possible_paths = [
            home / '.local/share/piper/voices',
            '/usr/share/piper/voices',
            '/opt/piper/voices'
        ]

        for path in possible_paths:
            if path.exists():
                return str(path)

        return None

    def generate(self, text: str, output_path: str, language: str = 'zh') -> Dict:
        """
        Generate speech using Piper

        Models:
        - zh_CN-huayan-medium (Chinese, female)
        - en_US-lessac-medium (English, male)
        """
        try:
            model_name = 'zh_CN-huayan-medium' if language == 'zh' else 'en_US-lessac-medium'

            cmd = [
                'piper',
                '--model', model_name,
                '--output_file', output_path
            ]

            result = subprocess.run(
                cmd,
                input=text.encode('utf-8'),
                capture_output=True,
                timeout=60
            )

            if result.returncode == 0:
                duration = self._get_audio_duration(output_path)
                return {
                    'audio_path': output_path,
                    'duration': duration,
                    'success': True,
                    'provider': 'piper'
                }
            else:
                return {
                    'audio_path': None,
                    'duration': 0,
                    'success': False,
                    'error': result.stderr.decode()
                }

        except Exception as e:
            return {
                'audio_path': None,
                'duration': 0,
                'success': False,
                'error': str(e)
            }

    def _get_audio_duration(self, audio_path: str) -> float:
        """Get audio duration using ffprobe"""
        try:
            cmd = [
                'ffprobe',
                '-v', 'error',
                '-show_entries', 'format=duration',
                '-of', 'default=noprint_wrappers=1:nokey=1',
                audio_path
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return float(result.stdout.strip())
        except Exception:
            return 0.0


class CoquiTTS(LocalTTSProvider):
    """
    Coqui TTS - High quality local TTS
    https://github.com/coqui-ai/TTS
    Install: pip install TTS
    """

    def __init__(self):
        try:
            from TTS.api import TTS
            self.tts_engine = TTS
            self.available = True
        except ImportError:
            self.available = False

    def generate(self, text: str, output_path: str, language: str = 'zh') -> Dict:
        """Generate speech using Coqui TTS"""
        if not self.available:
            return {
                'audio_path': None,
                'duration': 0,
                'success': False,
                'error': 'Coqui TTS not installed. Run: pip install TTS'
            }

        try:
            from TTS.api import TTS

            # Choose model based on language
            if language == 'zh':
                model_name = "tts_models/zh-CN/baker/tacotron2-DDC-GST"
            else:
                model_name = "tts_models/en/ljspeech/tacotron2-DDC"

            tts = TTS(model_name=model_name)
            tts.tts_to_file(text=text, file_path=output_path)

            duration = self._get_audio_duration(output_path)

            return {
                'audio_path': output_path,
                'duration': duration,
                'success': True,
                'provider': 'coqui'
            }

        except Exception as e:
            return {
                'audio_path': None,
                'duration': 0,
                'success': False,
                'error': str(e)
            }

    def _get_audio_duration(self, audio_path: str) -> float:
        try:
            cmd = [
                'ffprobe',
                '-v', 'error',
                '-show_entries', 'format=duration',
                '-of', 'default=noprint_wrappers=1:nokey=1',
                audio_path
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return float(result.stdout.strip())
        except Exception:
            return 0.0


class EdgeTTS(LocalTTSProvider):
    """
    Edge TTS - Free Microsoft Edge TTS (no API key needed)
    https://github.com/rany2/edge-tts
    Install: pip install edge-tts
    """

    def __init__(self):
        try:
            import edge_tts
            self.available = True
        except ImportError:
            self.available = False

    def generate(self, text: str, output_path: str, language: str = 'zh') -> Dict:
        """Generate speech using Edge TTS"""
        if not self.available:
            return {
                'audio_path': None,
                'duration': 0,
                'success': False,
                'error': 'Edge TTS not installed. Run: pip install edge-tts'
            }

        try:
            # Choose voice based on language
            if language == 'zh':
                voice = 'zh-CN-XiaoxiaoNeural'  # Female Chinese
            else:
                voice = 'en-US-JennyNeural'  # Female English

            # Run edge-tts command
            cmd = [
                'edge-tts',
                '--voice', voice,
                '--text', text,
                '--write-media', output_path
            ]

            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)

            if result.returncode == 0:
                duration = self._get_audio_duration(output_path)
                return {
                    'audio_path': output_path,
                    'duration': duration,
                    'success': True,
                    'provider': 'edge-tts'
                }
            else:
                return {
                    'audio_path': None,
                    'duration': 0,
                    'success': False,
                    'error': result.stderr
                }

        except Exception as e:
            return {
                'audio_path': None,
                'duration': 0,
                'success': False,
                'error': str(e)
            }

    def _get_audio_duration(self, audio_path: str) -> float:
        try:
            cmd = [
                'ffprobe',
                '-v', 'error',
                '-show_entries', 'format=duration',
                '-of', 'default=noprint_wrappers=1:nokey=1',
                audio_path
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return float(result.stdout.strip())
        except Exception:
            return 0.0


def get_tts_provider(config: Dict = None) -> LocalTTSProvider:
    """
    Get best available TTS provider

    Priority:
    1. Edge TTS (free, no API key, good quality)
    2. Piper (fast, offline)
    3. Coqui TTS (high quality, offline)
    4. OpenAI TTS (fallback, requires API key)

    Args:
        config: Configuration dict

    Returns:
        TTS provider instance
    """
    config = config or {}

    # Try Edge TTS first (free, no API key)
    edge = EdgeTTS()
    if edge.available:
        print("✓ Using Edge TTS (free, no API key)")
        return edge

    # Try Piper (fast local)
    try:
        piper = PiperTTS()
        if piper.model_path:
            print("✓ Using Piper TTS (local)")
            return piper
    except:
        pass

    # Try Coqui
    coqui = CoquiTTS()
    if coqui.available:
        print("✓ Using Coqui TTS (local)")
        return coqui

    # Fallback message
    print("⚠ No local TTS available")
    print("Install one of:")
    print("  - Edge TTS (recommended): pip install edge-tts")
    print("  - Piper: pip install piper-tts")
    print("  - Coqui: pip install TTS")
    print("  - Or use OpenAI TTS with API key")

    return None


# Test function
def test_tts_providers():
    """Test available TTS providers"""
    print("Testing TTS providers...\n")

    test_text = "你好，这是一个测试。" if True else "Hello, this is a test."

    providers = [
        ('Edge TTS', EdgeTTS()),
        ('Piper', PiperTTS()),
        ('Coqui', CoquiTTS())
    ]

    for name, provider in providers:
        if hasattr(provider, 'available') and not provider.available:
            print(f"✗ {name}: Not installed")
            continue

        print(f"Testing {name}...")
        result = provider.generate(test_text, f'/tmp/test_{name}.mp3', language='zh')

        if result['success']:
            print(f"✓ {name}: Success (duration: {result['duration']:.2f}s)")
        else:
            print(f"✗ {name}: {result.get('error', 'Failed')}")

        print()


if __name__ == '__main__':
    test_tts_providers()
