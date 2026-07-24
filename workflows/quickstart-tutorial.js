export const meta = {
  name: 'quickstart-tutorial',
  description: 'Generate a quickstart tutorial video with narration',
  phases: [
    { title: 'Analyze', detail: 'Read docs and code to understand the project' },
    { title: 'Plan', detail: 'Generate step-by-step operation script' },
    { title: 'Record', detail: 'Execute operations and capture video' },
    { title: 'Narrate', detail: 'Generate explanations and TTS audio' },
    { title: 'Compose', detail: 'Combine video, audio, and effects' }
  ]
}

// Parse arguments from user
const repoPath = args.repo || '~/csglite'
const docsPath = args.docs || `${repoPath}/README.md`
const outputPath = args.output || `./tutorial-quickstart-${Date.now()}.mp4`
const voice = args.voice || 'openai'
const lang = args.lang || 'zh'

// ============================================
// Phase 1: Analyze project
// ============================================
phase('Analyze')

const ANALYSIS_SCHEMA = {
  type: 'object',
  properties: {
    projectName: { type: 'string' },
    description: { type: 'string' },
    mainFeatures: {
      type: 'array',
      items: { type: 'string' }
    },
    installation: {
      type: 'object',
      properties: {
        commands: { type: 'array', items: { type: 'string' } },
        requirements: { type: 'array', items: { type: 'string' } }
      }
    },
    quickStart: {
      type: 'object',
      properties: {
        steps: {
          type: 'array',
          items: {
            type: 'object',
            properties: {
              action: { type: 'string' },
              command: { type: 'string' },
              expected: { type: 'string' }
            }
          }
        }
      }
    },
    webUI: {
      type: 'object',
      properties: {
        hasUI: { type: 'boolean' },
        url: { type: 'string' },
        port: { type: 'number' }
      }
    }
  }
}

log(`Analyzing project at ${repoPath}`)

const analysis = await agent(
  `Read the README and project structure at ${repoPath}.
   Extract:
   - Project name and description
   - 3-5 main features
   - Installation steps
   - Quick start guide (first 3-5 operations a user would do)
   - Whether it has a web UI and on what port

   Focus on what a BEGINNER needs to get started in 2-3 minutes.`,
  {
    phase: 'Analyze',
    schema: ANALYSIS_SCHEMA,
    effort: 'medium'
  }
)

if (!analysis) {
  throw new Error('Failed to analyze project')
}

log(`Found: ${analysis.projectName} - ${analysis.mainFeatures.length} features`)

// ============================================
// Phase 2: Plan operations
// ============================================
phase('Plan')

const PLAN_SCHEMA = {
  type: 'object',
  properties: {
    steps: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'number' },
          type: {
            type: 'string',
            enum: ['terminal', 'browser', 'wait', 'verify']
          },
          action: { type: 'string' },
          command: { type: 'string' },
          url: { type: 'string' },
          selector: { type: 'string' },
          narration: { type: 'string' },
          durationSeconds: { type: 'number' }
        },
        required: ['id', 'type', 'action', 'narration']
      }
    },
    totalDuration: { type: 'number' },
    title: { type: 'string' },
    subtitle: { type: 'string' }
  }
}

log('Planning tutorial steps')

const plan = await agent(
  `Based on this analysis:
   ${JSON.stringify(analysis, null, 2)}

   Create a detailed 2-3 minute tutorial plan with these steps:
   1. Show installation (terminal command)
   2. Run the first command to start the app
   3. If web UI exists, open browser and show 2-3 key features
   4. Demonstrate one complete workflow

   Each step needs:
   - type: 'terminal' for CLI, 'browser' for web interaction, 'wait' for pauses
   - action: what to do
   - command/url/selector: technical details
   - narration: natural ${lang === 'zh' ? 'Chinese' : 'English'} explanation (conversational, not robotic)
   - durationSeconds: how long this step takes

   Make narration sound like a friendly tutorial, not documentation.
   Use "我们" (we) not "用户" (user).`,
  {
    phase: 'Plan',
    schema: PLAN_SCHEMA,
    effort: 'high'
  }
)

if (!plan || !plan.steps || plan.steps.length === 0) {
  throw new Error('Failed to generate tutorial plan')
}

log(`Plan created: ${plan.steps.length} steps, ~${plan.totalDuration}s duration`)

// ============================================
// Phase 3: Record operations
// ============================================
phase('Record')

log('Starting screen recording')

const RECORD_SCHEMA = {
  type: 'object',
  properties: {
    videoClips: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          stepId: { type: 'number' },
          filePath: { type: 'string' },
          duration: { type: 'number' },
          success: { type: 'boolean' },
          error: { type: 'string' }
        }
      }
    },
    terminalClips: { type: 'array', items: { type: 'string' } },
    browserClips: { type: 'array', items: { type: 'string' } }
  }
}

// Record each step
const recording = await agent(
  `Execute and record these tutorial steps:
   ${JSON.stringify(plan.steps, null, 2)}

   For each step:
   - Terminal steps: use asciinema or script to record
   - Browser steps: use Playwright with video recording
   - Add 1-2 second pauses between major actions
   - Highlight click points with a red circle animation

   Save each clip separately and return paths.

   If a step fails, capture the error but continue to next step.`,
  {
    phase: 'Record',
    schema: RECORD_SCHEMA,
    effort: 'medium'
  }
)

if (!recording || !recording.videoClips || recording.videoClips.length === 0) {
  throw new Error('Recording failed - no video clips generated')
}

log(`Recorded ${recording.videoClips.length} clips`)

// ============================================
// Phase 4: Generate narration
// ============================================
phase('Narrate')

log('Generating narration audio')

const NARRATION_SCHEMA = {
  type: 'object',
  properties: {
    intro: {
      type: 'object',
      properties: {
        text: { type: 'string' },
        audioPath: { type: 'string' },
        duration: { type: 'number' }
      }
    },
    stepNarrations: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          stepId: { type: 'number' },
          text: { type: 'string' },
          audioPath: { type: 'string' },
          duration: { type: 'number' },
          startTime: { type: 'number' }
        }
      }
    },
    outro: {
      type: 'object',
      properties: {
        text: { type: 'string' },
        audioPath: { type: 'string' },
        duration: { type: 'number' }
      }
    }
  }
}

const narration = await agent(
  `Generate natural narration for this tutorial:

   Title: ${plan.title}
   Steps: ${JSON.stringify(plan.steps.map(s => ({ id: s.id, narration: s.narration })), null, 2)}

   Create:
   1. Intro (5-10 seconds): Welcome and brief overview
   2. Step narrations: Polish the narration text for each step, make it flow naturally
   3. Outro (5 seconds): Wrap-up and next steps suggestion

   Language: ${lang === 'zh' ? 'Chinese (Simplified)' : 'English'}
   Style: Friendly, conversational, encouraging

   Then use ${voice} TTS to generate audio files.
   Return the audio file paths and timing.`,
  {
    phase: 'Narrate',
    schema: NARRATION_SCHEMA,
    effort: 'medium'
  }
)

if (!narration) {
  throw new Error('Failed to generate narration')
}

log(`Narration generated: intro + ${narration.stepNarrations.length} steps + outro`)

// ============================================
// Phase 5: Compose final video
// ============================================
phase('Compose')

log('Composing final video with FFmpeg')

const COMPOSE_SCHEMA = {
  type: 'object',
  properties: {
    outputPath: { type: 'string' },
    duration: { type: 'number' },
    resolution: { type: 'string' },
    fileSize: { type: 'string' },
    success: { type: 'boolean' }
  }
}

const result = await agent(
  `Compose the final tutorial video using FFmpeg:

   Video clips: ${JSON.stringify(recording.videoClips)}
   Audio: ${JSON.stringify(narration)}
   Output: ${outputPath}

   Steps:
   1. Concatenate video clips in order
   2. Overlay audio narration at proper timestamps
   3. Add title card (3 seconds): "${plan.title}" with subtitle "${plan.subtitle}"
   4. Add subtle transitions between clips (0.5s fade)
   5. Burn in subtitles (optional, from narration text)
   6. Add click highlights (red circles that pulse)
   7. Export as H.264 MP4, 1080p, 30fps

   FFmpeg command structure:
   - Input: all video clips + audio files
   - Filter complex: concat + overlay + fade + drawtext
   - Output: ${outputPath}

   Return the final video details.`,
  {
    phase: 'Compose',
    schema: COMPOSE_SCHEMA,
    effort: 'low'
  }
)

if (!result || !result.success) {
  throw new Error('Video composition failed')
}

log(`Video composed successfully: ${result.outputPath}`)

// Return final result
return {
  success: true,
  video: result.outputPath,
  duration: result.duration,
  resolution: result.resolution,
  fileSize: result.fileSize,
  metadata: {
    title: plan.title,
    subtitle: plan.subtitle,
    steps: plan.steps.length,
    language: lang,
    scenario: 'quickstart'
  },
  summary: `Generated ${plan.title} tutorial video:
- ${plan.steps.length} steps demonstrated
- ${Math.round(result.duration)} seconds total
- Output: ${result.outputPath}

The video shows: ${analysis.mainFeatures.slice(0, 3).join(', ')}`
}