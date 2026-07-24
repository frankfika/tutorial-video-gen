"""
Playwright automation helpers for recording browser interactions
"""
import asyncio
from playwright.async_api import async_playwright, Page
from typing import List, Dict, Optional
import json

async def record_browser_demo(
    url: str,
    steps: List[Dict],
    output_path: str,
    viewport_size: Dict = {'width': 1920, 'height': 1080}
) -> Dict[str, any]:
    """
    Record browser interactions as video

    Args:
        url: Starting URL
        steps: List of {action, target, value, wait_after}
        output_path: Video output path
        viewport_size: Browser viewport dimensions

    Returns:
        Dict with video_path, duration, success
    """
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport=viewport_size,
            record_video_dir=str(Path(output_path).parent),
            record_video_size=viewport_size
        )
        page = await context.new_page()

        try:
            # Navigate to URL
            await page.goto(url)
            await page.wait_for_load_state('networkidle')

            # Execute steps
            for step in steps:
                action = step['action']
                target = step.get('target')
                value = step.get('value')
                wait = step.get('wait_after', 1000)

                if action == 'click':
                    await _click_with_highlight(page, target)
                elif action == 'type':
                    await _type_with_highlight(page, target, value)
                elif action == 'hover':
                    await page.hover(target)
                elif action == 'scroll':
                    await page.evaluate(f"window.scrollBy(0, {value})")
                elif action == 'wait':
                    await asyncio.sleep(value / 1000)
                elif action == 'screenshot':
                    await page.screenshot(path=value)
                elif action == 'navigate':
                    await page.goto(target)
                    await page.wait_for_load_state('networkidle')

                # Wait after action
                await asyncio.sleep(wait / 1000)

            # Close and save video
            await context.close()
            await browser.close()

            # Get video path
            video = await page.video.path()

            return {
                'video_path': str(video),
                'duration': await _get_video_duration(video),
                'success': True
            }

        except Exception as e:
            await browser.close()
            return {
                'video_path': None,
                'duration': 0,
                'success': False,
                'error': str(e)
            }

async def _click_with_highlight(page: Page, selector: str):
    """Click element with visual highlight"""
    # Add highlight circle
    await page.evaluate(f"""
        (selector) => {{
            const element = document.querySelector(selector);
            if (!element) return;

            const rect = element.getBoundingClientRect();
            const circle = document.createElement('div');
            circle.style.position = 'fixed';
            circle.style.left = (rect.left + rect.width/2 - 30) + 'px';
            circle.style.top = (rect.top + rect.height/2 - 30) + 'px';
            circle.style.width = '60px';
            circle.style.height = '60px';
            circle.style.border = '3px solid #C4612F';
            circle.style.borderRadius = '50%';
            circle.style.pointerEvents = 'none';
            circle.style.zIndex = '10000';
            circle.style.animation = 'pulse 0.6s ease-out';

            const style = document.createElement('style');
            style.textContent = `
                @keyframes pulse {{
                    0% {{ transform: scale(1); opacity: 1; }}
                    100% {{ transform: scale(1.5); opacity: 0; }}
                }}
            `;
            document.head.appendChild(style);
            document.body.appendChild(circle);

            setTimeout(() => circle.remove(), 600);
        }}
    """, selector)

    await asyncio.sleep(0.3)
    await page.click(selector)
    await asyncio.sleep(0.3)

async def _type_with_highlight(page: Page, selector: str, text: str):
    """Type text with field highlight"""
    await page.evaluate(f"""
        (selector) => {{
            const element = document.querySelector(selector);
            if (element) {{
                element.style.outline = '3px solid #C4612F';
                element.style.outlineOffset = '2px';
            }}
        }}
    """, selector)

    await asyncio.sleep(0.2)
    await page.type(selector, text, delay=100)  # Slow typing for visibility
    await asyncio.sleep(0.3)

    await page.evaluate(f"""
        (selector) => {{
            const element = document.querySelector(selector);
            if (element) {{
                element.style.outline = '';
                element.style.outlineOffset = '';
            }}
        }}
    """, selector)

async def capture_ui_snapshot(page: Page) -> Dict:
    """Capture page structure for AI analysis"""
    snapshot = await page.evaluate("""
        () => {
            function getElementInfo(el) {
                const rect = el.getBoundingClientRect();
                return {
                    tag: el.tagName.toLowerCase(),
                    text: el.innerText?.slice(0, 50),
                    id: el.id,
                    class: el.className,
                    href: el.href,
                    role: el.getAttribute('role'),
                    visible: rect.width > 0 && rect.height > 0,
                    position: {
                        x: rect.left,
                        y: rect.top,
                        width: rect.width,
                        height: rect.height
                    }
                };
            }

            const interactive = document.querySelectorAll(
                'button, a, input, select, textarea, [role="button"], [role="link"]'
            );

            return Array.from(interactive)
                .map(getElementInfo)
                .filter(el => el.visible);
        }
    """)

    return snapshot

async def record_terminal_session(
    commands: List[str],
    output_path: str,
    working_dir: Optional[str] = None
) -> Dict[str, any]:
    """
    Record terminal session using asciinema

    Args:
        commands: List of shell commands
        output_path: Output path (.cast for asciinema)
        working_dir: Working directory

    Returns:
        Dict with recording_path, duration, success
    """
    import subprocess
    from pathlib import Path

    try:
        # Create a script to run commands
        script_content = "#!/bin/bash\\nset -e\\n"
        for cmd in commands:
            script_content += f"echo '$ {cmd}'\\n"
            script_content += f"{cmd}\\n"
            script_content += "sleep 1\\n"

        script_path = Path(output_path).parent / "temp_script.sh"
        with open(script_path, 'w') as f:
            f.write(script_content)

        script_path.chmod(0o755)

        # Record with asciinema
        asciinema_cmd = [
            'asciinema', 'rec',
            '--command', str(script_path),
            '--overwrite',
            output_path
        ]

        if working_dir:
            asciinema_cmd.extend(['--cwd', working_dir])

        result = subprocess.run(
            asciinema_cmd,
            capture_output=True,
            text=True,
            timeout=300
        )

        # Clean up
        script_path.unlink()

        if result.returncode == 0:
            return {
                'recording_path': output_path,
                'duration': _get_asciinema_duration(output_path),
                'success': True
            }
        else:
            return {
                'recording_path': None,
                'duration': 0,
                'success': False,
                'error': result.stderr
            }

    except Exception as e:
        return {
            'recording_path': None,
            'duration': 0,
            'success': False,
            'error': str(e)
        }

def _get_asciinema_duration(cast_path: str) -> float:
    """Get duration from asciinema recording"""
    try:
        with open(cast_path, 'r') as f:
            lines = f.readlines()
            if len(lines) > 1:
                last_event = json.loads(lines[-1])
                return last_event[0]  # Timestamp
    except Exception:
        pass
    return 0.0

async def convert_asciinema_to_video(
    cast_path: str,
    output_path: str,
    theme: str = 'monokai'
) -> bool:
    """
    Convert asciinema recording to video

    Args:
        cast_path: Input .cast file
        output_path: Output video path
        theme: Color theme

    Returns:
        Success boolean
    """
    import subprocess

    try:
        cmd = [
            'agg',  # asciinema gif generator
            cast_path,
            output_path,
            '--theme', theme,
            '--font-size', '18',
            '--speed', '1.5'
        ]

        result = subprocess.run(cmd, capture_output=True, timeout=120)
        return result.returncode == 0
    except Exception:
        return False
