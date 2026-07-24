export const meta = {
  name: 'feature-tour-tutorial',
  description: 'Generate a comprehensive feature tour video',
  phases: [
    { title: 'Discover', detail: 'Map all features and UI components' },
    { title: 'Prioritize', detail: 'Select and order key features' },
    { title: 'Record', detail: 'Capture feature demonstrations' },
    { title: 'Narrate', detail: 'Generate detailed explanations' },
    { title: 'Compose', detail: 'Create final video with chapters' }
  ]
}

const url = args.url || 'http://localhost:11435'
const repoPath = args.repo || '~/csglite'
const duration = args.duration || 6 // target 6 minutes
const outputPath = args.output || `./tutorial-feature-tour-${Date.now()}.mp4`
const lang = args.lang || 'zh'

// ============================================
// Phase 1: Discover features
// ============================================
phase('Discover')

const DISCOVER_SCHEMA = {
  type: 'object',
  properties: {
    features: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          description: { type: 'string' },
          category: { type: 'string' },
          priority: { type: 'string', enum: ['high', 'medium', 'low'] },
          location: { type: 'string' },
          demoable: { type: 'boolean' }
        }
      }
    },
    uiSections: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          path: { type: 'string' },
          purpose: { type: 'string' }
        }
      }
    }
  }
}

log(`Discovering features at ${url}`)

const discovery = await agent(
  `Analyze the project at ${repoPath} and web UI at ${url}.

   Find all features mentioned in:
   - README.md
   - Documentation
   - Web UI navigation and pages

   For each feature, determine:
   - Name and description
   - Category (core, integration, ui, etc.)
   - Priority (how important for users)
   - Where to find it (CLI command, UI page, etc.)
   - Whether it can be demonstrated visually

   Also map out the UI structure (nav items, main sections).`,
  {
    phase: 'Discover',
    schema: DISCOVER_SCHEMA,
    effort: 'high'
  }
)

if (!discovery || !discovery.features) {
  throw new Error('Feature discovery failed')
}

log(`Discovered ${discovery.features.length} features across ${discovery.uiSections.length} UI sections`)

// ============================================
// Phase 2: Prioritize and plan
// ============================================
phase('Prioritize')

const TOUR_PLAN_SCHEMA = {
  type: 'object',
  properties: {
    chapters: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'number' },
          title: { type: 'string' },
          features: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                feature: { type: 'string' },
                demoSteps: {
                  type: 'array',
                  items: {
                    type: 'object',
                    properties: {
                      action: { type: 'string' },
                      target: { type: 'string' },
                      narration: { type: 'string' }
                    }
                  }
                }
              }
            }
          },
          durationSeconds: { type: 'number' }
        }
      }
    },
    totalDuration: { type: 'number' },
    title: { type: 'string' }
  }
}

log(`Planning ${duration}-minute feature tour`)

const tourPlan = await agent(
  `Create a ${duration}-minute feature tour plan from these features:
   ${JSON.stringify(discovery.features.filter(f => f.demoable), null, 2)}

   UI sections: ${JSON.stringify(discovery.uiSections, null, 2)}

   Organize into 3-5 chapters:
   1. Overview + Core Features (most important)
   2. Secondary Features
   3. Integrations/Advanced Features

   For each feature, create 2-4 demo steps showing:
   - How to access it
   - Key operations
   - Results/output

   Balance time: spend more on high-priority features.
   Make sure total duration is ~${duration * 60} seconds.

   Narration should be in ${lang === 'zh' ? 'Chinese' : 'English'}, conversational style.`,
  {
    phase: 'Prioritize',
    schema: TOUR_PLAN_SCHEMA,
    effort: 'high'
  }
)

if (!tourPlan || !tourPlan.chapters) {
  throw new Error('Tour planning failed')
}

log(`Tour planned: ${tourPlan.chapters.length} chapters, ${tourPlan.totalDuration}s total`)

// ============================================
// Phase 3: Record demonstrations
// ============================================
phase('Record')

log('Recording feature demonstrations')

const DEMO_RECORD_SCHEMA = {
  type: 'object',
  properties: {
    chapters: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          chapterId: { type: 'number' },
          videoPath: { type: 'string' },
          duration: { type: 'number' },
          thumbnailPath: { type: 'string' },
          success: { type: 'boolean' }
        }
      }
    }
  }
}

const recordings = await agent(
  `Record video demonstrations for this tour plan:
   ${JSON.stringify(tourPlan, null, 2)}

   Base URL: ${url}

   For each chapter:
   1. Start Playwright browser recording
   2. Navigate to relevant UI sections
   3. Perform demo steps (click, type, observe results)
   4. Highlight interactive elements (red circle pulse)
   5. Add 1s pause before major transitions
   6. Capture a thumbnail for chapter markers
   7. Save video clip

   Record each chapter as a separate clip.
   Use browser_start_video, browser_navigate, browser_click, etc.

   If a feature requires CLI, switch to terminal recording.`,
  {
    phase: 'Record',
    schema: DEMO_RECORD_SCHEMA,
    effort: 'medium'
  }
)

if (!recordings || !recordings.chapters) {
  throw new Error('Recording failed')
}

log(`Recorded ${recordings.chapters.length} chapter videos`)

// ============================================
// Phase 4: Generate narration
// ============================================
phase('Narrate')

log('Generating detailed narration')

const TOUR_NARRATION_SCHEMA = {
  type: 'object',
  properties: {
    intro: {
      type: 'object',
      properties: {
        text: { type: 'string' },
        audioPath: { type: 'string' }
      }
    },
    chapters: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          chapterId: { type: 'number' },
          title: { type: 'string' },
          narrations: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                text: { type: 'string' },
                audioPath: { type: 'string' },
                timestamp: { type: 'number' }
              }
            }
          }
        }
      }
    },
    outro: {
      type: 'object',
      properties: {
        text: { type: 'string' },
        audioPath: { type: 'string' }
      }
    }
  }
}

const narration = await agent(
  `Generate comprehensive narration for this feature tour:

   Tour plan: ${JSON.stringify(tourPlan, null, 2)}

   Create:
   1. Intro (10s): Welcome, overview of what will be covered
   2. Chapter narrations: For each feature demo, explain:
      - What the feature does
      - Why it's useful
      - How to use it
      - Tips or best practices
   3. Outro (8s): Summary, where to learn more

   Language: ${lang === 'zh' ? 'Chinese (Simplified)' : 'English'}
   Style: Professional but approachable, systematic

   Polish the narration to flow naturally between chapters.
   Add transitions like "接下来我们看看..." or "现在让我们来..."

   Generate audio with OpenAI TTS (alloy voice for Chinese, nova for English).`,
  {
    phase: 'Narrate',
    schema: TOUR_NARRATION_SCHEMA,
    effort: 'medium'
  }
)

if (!narration) {
  throw new Error('Narration generation failed')
}

log(`Narration complete: ${narration.chapters.length} chapters`)

// ============================================
// Phase 5: Compose with chapters
// ============================================
phase('Compose')

log('Composing final video with chapter markers')

const FINAL_VIDEO_SCHEMA = {
  type: 'object',
  properties: {
    outputPath: { type: 'string' },
    duration: { type: 'number' },
    chapters: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          title: { type: 'string' },
          timestamp: { type: 'number' }
        }
      }
    },
    fileSize: { type: 'string' },
    success: { type: 'boolean' }
  }
}

const finalVideo = await agent(
  `Compose the feature tour video:

   Video clips: ${JSON.stringify(recordings.chapters)}
   Audio narration: ${JSON.stringify(narration)}
   Output: ${outputPath}

   Steps:
   1. Create title card (5s): "${tourPlan.title}"
   2. Concatenate chapter videos with transitions
   3. Overlay narration audio at correct timestamps
   4. Add chapter markers (for YouTube/video players):
      ${tourPlan.chapters.map((c, i) => `${i + 1}. ${c.title}`).join('\n      ')}
   5. Add chapter title overlays (bottom-left, 2s fade in/out)
   6. Burn in subtitles (from narration text)
   7. Add outro card with "Learn more: [URL]"

   FFmpeg composition:
   - H.264, 1080p, 30fps
   - AAC audio, 128kbps
   - Chapter metadata for video player navigation

   Return final video details with chapter timestamps.`,
  {
    phase: 'Compose',
    schema: FINAL_VIDEO_SCHEMA,
    effort: 'low'
  }
)

if (!finalVideo || !finalVideo.success) {
  throw new Error('Video composition failed')
}

log(`Feature tour video complete: ${finalVideo.outputPath}`)

return {
  success: true,
  video: finalVideo.outputPath,
  duration: finalVideo.duration,
  chapters: finalVideo.chapters,
  fileSize: finalVideo.fileSize,
  metadata: {
    title: tourPlan.title,
    chapterCount: tourPlan.chapters.length,
    featuresShown: discovery.features.filter(f => f.demoable).length,
    language: lang,
    scenario: 'feature-tour'
  },
  summary: `Generated comprehensive feature tour:
- ${tourPlan.chapters.length} chapters
- ${discovery.features.filter(f => f.demoable).length} features demonstrated
- ${Math.round(finalVideo.duration / 60)} minutes total
- Output: ${finalVideo.outputPath}

Chapters:
${finalVideo.chapters.map((c, i) => `${i + 1}. ${c.title} (${Math.floor(c.timestamp / 60)}:${String(Math.floor(c.timestamp % 60)).padStart(2, '0')})`).join('\n')}`
}