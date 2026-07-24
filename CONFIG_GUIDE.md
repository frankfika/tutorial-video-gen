# Configuration Guide - Local vs Cloud

## 🎯 Three Deployment Modes

### Mode 1: **Fully Local** (推荐 - No API Keys Needed)
使用CSGLite本地模型 + 免费TTS，完全不需要API密钥

### Mode 2: **Hybrid** (平衡)
使用本地LLM + 云端TTS，或云端LLM + 本地TTS

### Mode 3: **Cloud** (最高质量)
使用OpenAI/Anthropic API + OpenAI TTS

---

## 🟢 Mode 1: Fully Local (推荐)

### Prerequisites
1. **CSGLite 运行中**
   ```bash
   csghub-lite serve
   ```

2. **安装免费TTS (选一个)**
   ```bash
   # Edge TTS (推荐 - 免费，高质量，支持中文)
   pip install edge-tts
   
   # 或 Piper (快速，离线)
   pip install piper-tts
   
   # 或 Coqui (最高质量，离线)
   pip install TTS
   ```

### Configuration
创建 `~/.claude/skills/tutorial-video-gen/config.yaml`:

```yaml
mode: local

llm:
  provider: csglite
  base_url: http://localhost:11435
  model: Qwen/Qwen2.5-7B-Instruct  # 使用已下载的模型

tts:
  provider: edge-tts  # 或 piper, coqui
  voice_zh: zh-CN-XiaoxiaoNeural
  voice_en: en-US-JennyNeural
```

### Advantages
- ✅ **完全免费** - 无API费用
- ✅ **隐私保护** - 数据不离开本地
- ✅ **无限制** - 不受API配额限制
- ✅ **离线工作** - 不需要网络（除Edge TTS）

### Disadvantages
- ⚠️ 需要本地运行CSGLite
- ⚠️ 质量取决于本地模型大小
- ⚠️ 生成速度取决于硬件

---

## 🟡 Mode 2: Hybrid

### Option A: Local LLM + Cloud TTS
```yaml
mode: hybrid

llm:
  provider: csglite
  base_url: http://localhost:11435
  model: Qwen/Qwen2.5-7B-Instruct

tts:
  provider: openai
  api_key: sk-...
  voice: alloy
```

### Option B: Cloud LLM + Local TTS
```yaml
mode: hybrid

llm:
  provider: openai-compatible
  base_url: https://api.deepseek.com/v1
  api_key: sk-...
  model: deepseek-chat

tts:
  provider: edge-tts
  voice_zh: zh-CN-XiaoxiaoNeural
```

### 推荐组合
- **DeepSeek (LLM) + Edge TTS** - 成本低，质量好
- **Local Qwen (LLM) + OpenAI TTS** - 分析免费，配音高质量

---

## 🔴 Mode 3: Cloud (Highest Quality)

### Configuration
```yaml
mode: cloud

llm:
  provider: openai
  api_key: sk-...
  model: gpt-4

tts:
  provider: openai
  api_key: sk-...
  voice: alloy
```

### Cost Estimation (per video)
- **GPT-4 分析**: ~$0.10 - $0.30
- **OpenAI TTS**: ~$0.03 - $0.05
- **总计**: ~$0.15 - $0.35 per video

---

## 🚀 Quick Setup by Use Case

### Case 1: 个人项目，注重隐私
```bash
# 使用完全本地方案
pip install edge-tts
csghub-lite serve
/tutorial-video-gen quickstart --mode local
```

### Case 2: 公司项目，需要高质量
```bash
# 使用OpenAI
export OPENAI_API_KEY=sk-...
/tutorial-video-gen quickstart --mode cloud
```

### Case 3: 预算有限，需要批量生成
```bash
# 使用DeepSeek + 免费TTS
pip install edge-tts
export DEEPSEEK_API_KEY=sk-...
/tutorial-video-gen quickstart --mode hybrid
```

---

## 📊 Provider Comparison

### LLM Providers

| Provider | Cost | Quality | Speed | Privacy | Notes |
|----------|------|---------|-------|---------|-------|
| **CSGLite (Local)** | 免费 | 好 | 中等 | ✅ 完全本地 | 需要本地运行，推荐7B+模型 |
| **DeepSeek** | $0.14/1M tokens | 很好 | 快 | ⚠️ 云端 | 性价比最高的云端方案 |
| **Kimi** | $0.15/1M tokens | 很好 | 快 | ⚠️ 云端 | 中文优化 |
| **OpenAI GPT-4** | $10/1M tokens | 最好 | 快 | ⚠️ 云端 | 质量最高但贵 |
| **Qwen (OpenCSG)** | 免费/付费 | 好 | 快 | ⚠️ 云端 | CSGHub平台提供 |

### TTS Providers

| Provider | Cost | Quality | Speed | Languages | Installation |
|----------|------|---------|-------|-----------|--------------|
| **Edge TTS** | 免费 | 很好 | 快 | 40+ | `pip install edge-tts` |
| **Piper** | 免费 | 好 | 很快 | 20+ | `pip install piper-tts` |
| **Coqui TTS** | 免费 | 很好 | 中等 | 10+ | `pip install TTS` |
| **OpenAI TTS** | $15/1M chars | 最好 | 快 | 57+ | API key |
| **ElevenLabs** | $22/month | 最好 | 快 | 29+ | API key |

---

## 🎯 Recommended Setup

### For CSGLite Demo (当前项目)
```yaml
mode: local

llm:
  provider: csglite
  base_url: http://localhost:11435
  # 使用Qwen2.5-7B-Instruct或更大的模型
  model: Qwen/Qwen2.5-7B-Instruct

tts:
  provider: edge-tts
  voice_zh: zh-CN-XiaoxiaoNeural  # 中文女声
  voice_en: en-US-JennyNeural      # 英文女声
```

### Why This Setup?
1. ✅ **完全免费** - CSGLite本地推理 + Edge TTS免费
2. ✅ **隐私保护** - 代码和文档不离开本地
3. ✅ **高质量** - Qwen2.5模型能力强 + Edge TTS接近Azure质量
4. ✅ **简单** - 只需pip install edge-tts，其他都有
5. ✅ **展示CSGLite能力** - 用自己生成自己的教程

---

## 📝 Environment Variables

### Fully Local (.env)
```bash
# LLM
CSGLITE_URL=http://localhost:11435
CSGLITE_MODEL=Qwen/Qwen2.5-7B-Instruct

# TTS
TTS_PROVIDER=edge-tts
TTS_VOICE_ZH=zh-CN-XiaoxiaoNeural
TTS_VOICE_EN=en-US-JennyNeural
```

### Hybrid (.env)
```bash
# Option A: Local LLM + Cloud TTS
CSGLITE_URL=http://localhost:11435
CSGLITE_MODEL=Qwen/Qwen2.5-7B-Instruct
OPENAI_API_KEY=sk-...
TTS_PROVIDER=openai

# Option B: Cloud LLM + Local TTS
DEEPSEEK_API_KEY=sk-...
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
TTS_PROVIDER=edge-tts
```

### Cloud (.env)
```bash
OPENAI_API_KEY=sk-...
TTS_PROVIDER=openai
TTS_VOICE=alloy
```

---

## 🧪 Test Your Setup

```bash
# Test local LLM
python3 ~/.claude/skills/tutorial-video-gen/utils/llm_provider.py

# Test TTS providers
python3 ~/.claude/skills/tutorial-video-gen/utils/local_tts.py

# Full system test
python3 ~/.claude/skills/tutorial-video-gen/test.py
```

---

## 💡 Pro Tips

### 1. Model Selection (for Local)
- **7B模型** (Qwen2.5-7B) - 最低推荐，适合大部分场景
- **14B模型** (Qwen2.5-14B) - 更好的质量
- **32B+模型** - 最佳质量但需要更多内存

### 2. Cost Optimization
```bash
# 分析用本地，配音用云端（最佳性价比）
LLM_PROVIDER=csglite TTS_PROVIDER=openai /tutorial-video-gen quickstart
```

### 3. Quality vs Speed
- **快速模式**: Local 7B + Piper (2-3分钟)
- **平衡模式**: Local 14B + Edge TTS (5-6分钟)
- **高质量**: GPT-4 + OpenAI TTS (8-10分钟)

### 4. Batch Generation
```bash
# 使用本地模型批量生成，无API配额限制
for project in app1 app2 app3; do
  /tutorial-video-gen quickstart --repo ~/$project --mode local
done
```

---

## 🎉 Recommended: Start with Fully Local

```bash
# 1. 确保CSGLite运行
csghub-lite serve

# 2. 安装免费TTS
pip install edge-tts

# 3. 生成第一个视频
/tutorial-video-gen quickstart --repo ~/csglite --mode local

# 4. 如果需要更高质量，再考虑升级到云端TTS
```

**这样你可以完全免费地生成教程视频，不需要任何API密钥！**
