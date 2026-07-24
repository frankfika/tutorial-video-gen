"""
Example: Generate CSGLite Quickstart Tutorial

This demonstrates how the workflow would be invoked and what it produces.
"""
import json

# Example workflow invocation
example_config = {
    "scenario": "quickstart",
    "args": {
        "repo": "~/csglite",
        "docs": "~/csglite/README.md",
        "output": "./csglite-quickstart-tutorial.mp4",
        "lang": "zh",
        "voice": "openai"
    }
}

# Expected phases
phases = [
    {
        "phase": "Analyze",
        "description": "AI读取README和代码，理解项目结构",
        "output": {
            "projectName": "CSGLite",
            "description": "轻量级本地大模型运行工具",
            "mainFeatures": [
                "一键下载和运行模型",
                "本地推理（llama.cpp）",
                "OpenAI兼容的REST API",
                "Web UI管理界面",
                "第三方提供商集成"
            ],
            "installation": {
                "commands": [
                    "curl -fsSL https://hub.opencsg.com/csghub-lite/install.sh | sh"
                ],
                "requirements": ["macOS/Linux", "llama.cpp"]
            },
            "quickStart": {
                "steps": [
                    {"action": "运行模型", "command": "csghub-lite run Qwen/Qwen3-0.6B-GGUF"},
                    {"action": "搜索模型", "command": "csghub-lite search qwen"},
                    {"action": "查看运行状态", "command": "csghub-lite ps"}
                ]
            }
        }
    },
    {
        "phase": "Plan",
        "description": "生成详细的教程脚本",
        "output": {
            "title": "CSGLite 快速上手指南",
            "subtitle": "2分钟学会使用本地大模型",
            "steps": [
                {
                    "id": 1,
                    "type": "terminal",
                    "action": "显示安装命令",
                    "command": "curl -fsSL https://hub.opencsg.com/csghub-lite/install.sh | sh",
                    "narration": "首先我们来安装CSGLite，只需要一行命令就可以完成安装",
                    "durationSeconds": 15
                },
                {
                    "id": 2,
                    "type": "terminal",
                    "action": "运行第一个模型",
                    "command": "csghub-lite run Qwen/Qwen3-0.6B-GGUF",
                    "narration": "安装完成后，我们运行第一个模型。这个命令会自动下载模型、启动服务器、并打开聊天界面",
                    "durationSeconds": 30
                },
                {
                    "id": 3,
                    "type": "terminal",
                    "action": "与模型对话",
                    "command": "输入: 你好",
                    "narration": "现在我们可以直接在终端里和模型对话了。输入消息后按回车，模型会实时返回回复",
                    "durationSeconds": 20
                },
                {
                    "id": 4,
                    "type": "browser",
                    "action": "打开Web UI",
                    "url": "http://localhost:11435",
                    "narration": "CSGLite还提供了一个Web界面。在浏览器打开这个地址，就可以看到模型库、聊天界面等功能",
                    "durationSeconds": 25
                },
                {
                    "id": 5,
                    "type": "browser",
                    "action": "演示模型库",
                    "selector": "[data-page='library']",
                    "narration": "在模型库页面，你可以管理已下载的模型，查看运行状态，或者下载新的模型",
                    "durationSeconds": 20
                },
                {
                    "id": 6,
                    "type": "terminal",
                    "action": "查看运行状态",
                    "command": "csghub-lite ps",
                    "narration": "回到终端，使用ps命令可以查看当前运行的模型。模型在退出后会保持加载5分钟，再次连接时无需等待",
                    "durationSeconds": 15
                }
            ],
            "totalDuration": 125
        }
    },
    {
        "phase": "Record",
        "description": "执行操作并录制视频",
        "output": {
            "videoClips": [
                {"stepId": 1, "filePath": "/tmp/clip-install.mp4", "duration": 15, "success": True},
                {"stepId": 2, "filePath": "/tmp/clip-first-run.mp4", "duration": 30, "success": True},
                {"stepId": 3, "filePath": "/tmp/clip-chat.mp4", "duration": 20, "success": True},
                {"stepId": 4, "filePath": "/tmp/clip-webui-open.mp4", "duration": 25, "success": True},
                {"stepId": 5, "filePath": "/tmp/clip-library.mp4", "duration": 20, "success": True},
                {"stepId": 6, "filePath": "/tmp/clip-ps.mp4", "duration": 15, "success": True}
            ],
            "terminalClips": [
                "/tmp/clip-install.mp4",
                "/tmp/clip-first-run.mp4",
                "/tmp/clip-chat.mp4",
                "/tmp/clip-ps.mp4"
            ],
            "browserClips": [
                "/tmp/clip-webui-open.mp4",
                "/tmp/clip-library.mp4"
            ]
        }
    },
    {
        "phase": "Narrate",
        "description": "生成解说词和语音",
        "output": {
            "intro": {
                "text": "欢迎来到CSGLite快速上手指南。CSGLite是一个轻量级工具，让你能在本地轻松运行大语言模型。接下来两分钟，我们会演示如何安装、运行第一个模型、并使用Web界面管理模型。",
                "audioPath": "/tmp/narration-intro.mp3",
                "duration": 12
            },
            "stepNarrations": [
                {
                    "stepId": 1,
                    "text": "首先我们来安装CSGLite，只需要一行命令就可以完成安装",
                    "audioPath": "/tmp/narration-step1.mp3",
                    "duration": 5,
                    "startTime": 12
                },
                {
                    "stepId": 2,
                    "text": "安装完成后，我们运行第一个模型。这个命令会自动下载模型、启动服务器、并打开聊天界面",
                    "audioPath": "/tmp/narration-step2.mp3",
                    "duration": 8,
                    "startTime": 27
                },
                # ... more steps
            ],
            "outro": {
                "text": "好了，现在你已经学会了CSGLite的基本使用。你可以访问文档了解更多功能，比如API集成、第三方模型提供商、以及AI应用配置。开始享受本地大模型的强大能力吧！",
                "audioPath": "/tmp/narration-outro.mp3",
                "duration": 10
            }
        }
    },
    {
        "phase": "Compose",
        "description": "合成最终视频",
        "output": {
            "outputPath": "./csglite-quickstart-tutorial.mp4",
            "duration": 145,
            "resolution": "1920x1080",
            "fileSize": "45.3 MB",
            "success": True
        }
    }
]

# Print example workflow
print("=" * 60)
print("CSGLite Quickstart Tutorial - Workflow Example")
print("=" * 60)
print()
print(f"Configuration: {json.dumps(example_config, indent=2, ensure_ascii=False)}")
print()

for i, phase in enumerate(phases, 1):
    print(f"\n[Phase {i}] {phase['phase']}")
    print(f"  {phase['description']}")
    print(f"  Output: {phase['output'].get('projectName') or phase['output'].get('title') or phase['output'].get('outputPath') or '...'}")

print("\n" + "=" * 60)
print("Final Output:")
print("=" * 60)
final = phases[-1]["output"]
print(f"""
✓ Video generated successfully!

📹 File: {final['outputPath']}
⏱️  Duration: {final['duration']} seconds ({final['duration'] // 60}:{final['duration'] % 60:02d})
📐 Resolution: {final['resolution']}
💾 Size: {final['fileSize']}

The video includes:
- Professional title card
- 6 step-by-step demonstrations
- Natural Chinese narration
- Visual click highlights
- Smooth transitions
- Closing card with resources

Ready to share or upload to platforms like:
- YouTube (with auto-generated chapters)
- Bilibili
- Internal training portal
- Documentation site
""")

print("\n" + "=" * 60)
print("To generate this video, run:")
print("=" * 60)
print(f"  /tutorial-video-gen quickstart --repo ~/csglite --lang zh")
print()
