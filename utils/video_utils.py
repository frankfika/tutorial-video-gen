"""
Helper utilities for tutorial video generation
"""
import subprocess
import json
from pathlib import Path
from typing import List, Dict, Optional

def generate_tts_audio(
    text: str,
    output_path: str,
    provider: str = 'openai',
    voice: str = 'alloy',
    language: str = 'zh'
) -> Dict[str, any]:
    """
    Generate TTS audio from text

    Args:
        text: Text to convert to speech
        output_path: Where to save audio file
        provider: TTS provider (openai, elevenlabs, azure)
        voice: Voice ID
        language: Language code (zh, en)

    Returns:
        Dict with audio_path, duration, success
    """
    if provider == 'openai':
        return _generate_openai_tts(text, output_path, voice)
    elif provider == 'elevenlabs':
        return _generate_elevenlabs_tts(text, output_path, voice)
    elif provider == 'azure':
        return _generate_azure_tts(text, output_path, voice, language)
    else:
        raise ValueError(f"Unknown TTS provider: {provider}")

def _generate_openai_tts(text: str, output_path: str, voice: str) -> Dict:
    """Generate TTS using OpenAI API"""
    try:
        from openai import OpenAI
        client = OpenAI()

        response = client.audio.speech.create(
            model="tts-1-hd",
            voice=voice,
            input=text
        )

        response.stream_to_file(output_path)

        # Get duration using ffprobe
        duration = _get_audio_duration(output_path)

        return {
            'audio_path': output_path,
            'duration': duration,
            'success': True
        }
    except Exception as e:
        return {
            'audio_path': None,
            'duration': 0,
            'success': False,
            'error': str(e)
        }

def _generate_elevenlabs_tts(text: str, output_path: str, voice_id: str) -> Dict:
    """Generate TTS using ElevenLabs API"""
    try:
        import requests
        import os

        api_key = os.environ.get('ELEVENLABS_API_KEY')
        if not api_key:
            raise ValueError("ELEVENLABS_API_KEY not set")

        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": api_key
        }

        data = {
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.75
            }
        }

        response = requests.post(url, json=data, headers=headers)
        response.raise_for_status()

        with open(output_path, 'wb') as f:
            f.write(response.content)

        duration = _get_audio_duration(output_path)

        return {
            'audio_path': output_path,
            'duration': duration,
            'success': True
        }
    except Exception as e:
        return {
            'audio_path': None,
            'duration': 0,
            'success': False,
            'error': str(e)
        }

def _generate_azure_tts(text: str, output_path: str, voice: str, language: str) -> Dict:
    """Generate TTS using Azure Speech Service"""
    try:
        import azure.cognitiveservices.speech as speechsdk
        import os

        speech_key = os.environ.get('AZURE_SPEECH_KEY')
        service_region = os.environ.get('AZURE_SPEECH_REGION', 'eastus')

        if not speech_key:
            raise ValueError("AZURE_SPEECH_KEY not set")

        speech_config = speechsdk.SpeechConfig(
            subscription=speech_key,
            region=service_region
        )

        # Map language to Azure voice
        voice_map = {
            'zh': 'zh-CN-XiaoxiaoNeural',
            'en': 'en-US-JennyNeural'
        }
        speech_config.speech_synthesis_voice_name = voice_map.get(language, voice)

        audio_config = speechsdk.audio.AudioOutputConfig(filename=output_path)

        synthesizer = speechsdk.SpeechSynthesizer(
            speech_config=speech_config,
            audio_config=audio_config
        )

        result = synthesizer.speak_text_async(text).get()

        if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
            duration = _get_audio_duration(output_path)
            return {
                'audio_path': output_path,
                'duration': duration,
                'success': True
            }
        else:
            return {
                'audio_path': None,
                'duration': 0,
                'success': False,
                'error': f"Speech synthesis failed: {result.reason}"
            }
    except Exception as e:
        return {
            'audio_path': None,
            'duration': 0,
            'success': False,
            'error': str(e)
        }

def _get_audio_duration(audio_path: str) -> float:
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

def compose_video_ffmpeg(
    video_clips: List[Dict],
    audio_clips: List[Dict],
    output_path: str,
    title: Optional[str] = None,
    subtitles: Optional[List[Dict]] = None,
    chapters: Optional[List[Dict]] = None
) -> Dict[str, any]:
    """
    Compose final video using FFmpeg

    Args:
        video_clips: List of {path, start_time, duration}
        audio_clips: List of {path, start_time, volume}
        output_path: Output video path
        title: Optional title card text
        subtitles: Optional subtitle data
        chapters: Optional chapter markers

    Returns:
        Dict with success, output_path, duration, file_size
    """
    try:
        # Build FFmpeg command
        inputs = []
        filter_complex = []

        # Add video inputs
        for i, clip in enumerate(video_clips):
            inputs.extend(['-i', clip['path']])

        # Add audio inputs
        audio_offset = len(video_clips)
        for i, audio in enumerate(audio_clips):
            inputs.extend(['-i', audio['path']])

        # Concatenate videos
        video_filter = f"concat=n={len(video_clips)}:v=1:a=0[outv]"
        filter_complex.append(video_filter)

        # Mix audio tracks
        if audio_clips:
            audio_inputs = ''.join(f"[{audio_offset + i}:a]" for i in range(len(audio_clips)))
            audio_filter = f"{audio_inputs}amix=inputs={len(audio_clips)}:duration=longest[outa]"
            filter_complex.append(audio_filter)

        # Build command
        cmd = ['ffmpeg', '-y'] + inputs

        if filter_complex:
            cmd.extend(['-filter_complex', ';'.join(filter_complex)])

        cmd.extend([
            '-map', '[outv]',
            '-map', '[outa]' if audio_clips else '0:a',
            '-c:v', 'libx264',
            '-preset', 'medium',
            '-crf', '23',
            '-c:a', 'aac',
            '-b:a', '128k',
            '-movflags', '+faststart',
            output_path
        ])

        # Execute
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)

        # Get output file info
        duration = _get_video_duration(output_path)
        file_size = Path(output_path).stat().st_size

        return {
            'success': True,
            'output_path': output_path,
            'duration': duration,
            'file_size': f"{file_size / 1024 / 1024:.2f} MB"
        }
    except subprocess.CalledProcessError as e:
        return {
            'success': False,
            'error': f"FFmpeg failed: {e.stderr}"
        }
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }

def _get_video_duration(video_path: str) -> float:
    """Get video duration using ffprobe"""
    try:
        cmd = [
            'ffprobe',
            '-v', 'error',
            '-show_entries', 'format=duration',
            '-of', 'default=noprint_wrappers=1:nokey=1',
            video_path
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return float(result.stdout.strip())
    except Exception:
        return 0.0

def add_highlight_circle(
    video_path: str,
    output_path: str,
    positions: List[Dict]
) -> bool:
    """
    Add pulsing red circles at click positions

    Args:
        video_path: Input video
        output_path: Output video with highlights
        positions: List of {x, y, timestamp, duration}

    Returns:
        Success boolean
    """
    try:
        # Build drawbox filter for each position
        filters = []
        for pos in positions:
            x, y, ts, dur = pos['x'], pos['y'], pos['timestamp'], pos['duration']
            # Create a pulsing circle using drawbox (approximation)
            filter_str = f"drawbox=x={x-25}:y={y-25}:w=50:h=50:color=red@0.6:t=3:enable='between(t,{ts},{ts+dur})'"
            filters.append(filter_str)

        cmd = [
            'ffmpeg', '-i', video_path,
            '-vf', ','.join(filters),
            '-c:a', 'copy',
            output_path
        ]

        subprocess.run(cmd, capture_output=True, check=True)
        return True
    except Exception:
        return False

def burn_subtitles(
    video_path: str,
    output_path: str,
    subtitles: List[Dict]
) -> bool:
    """
    Burn subtitles into video

    Args:
        video_path: Input video
        output_path: Output video with subtitles
        subtitles: List of {text, start_time, end_time}

    Returns:
        Success boolean
    """
    try:
        # Create SRT file
        srt_path = video_path.replace('.mp4', '.srt')
        with open(srt_path, 'w', encoding='utf-8') as f:
            for i, sub in enumerate(subtitles, 1):
                start = _format_srt_time(sub['start_time'])
                end = _format_srt_time(sub['end_time'])
                f.write(f"{i}\n{start} --> {end}\n{sub['text']}\n\n")

        # Burn subtitles
        cmd = [
            'ffmpeg', '-i', video_path,
            '-vf', f"subtitles={srt_path}:force_style='FontSize=24,PrimaryColour=&HFFFFFF,OutlineColour=&H000000,Outline=2'",
            '-c:a', 'copy',
            output_path
        ]

        subprocess.run(cmd, capture_output=True, check=True)

        # Clean up SRT
        Path(srt_path).unlink()
        return True
    except Exception:
        return False

def _format_srt_time(seconds: float) -> str:
    """Format seconds as SRT timestamp"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
