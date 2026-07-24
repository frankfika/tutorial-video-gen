export const meta = {
  name: 'developer-tutorial',
  description: 'Generate API integration and developer guide video',
  phases: [
    { title: 'API Analysis', detail: 'Extract API endpoints and patterns' },
    { title: 'Code Examples', detail: 'Generate integration code samples' },
    { title: 'Demo Build', detail: 'Create and record working examples' },
    { title: 'Explanation', detail: 'Generate technical narration' },
    { title: 'Final Edit', detail: 'Compose with code highlighting' }
  ]
}

const repoPath = args.repo || '~/csglite'
const apiDocs = args.apiDocs || `${repoPath}/docs/api`
const focus = args.focus || 'REST API'
const outputPath = args.output || `./tutorial-developer-${Date.now()}.mp4`
const lang = args.lang || 'zh'

// ============================================
// Phase 1: API Analysis
// ============================================
phase('API Analysis')

const API_ANALYSIS_SCHEMA = {
  type: 'object',
  properties: {
    endpoints: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          path: { type: 'string' },
          method: { type: 'string' },
          purpose: { type: 'string' },
          parameters: { type: 'array', items: { type: 'string' } },
          example: { type: 'string' }
        }
      }
    },
    authentication: {
      type: 'object',
      properties: {
        type: { type: 'string' },
        setup: { type: 'string' }
      }
    },
    sdks: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          language: { type: 'string' },
          package: { type: 'string' },
          installation: { type: 'string' }
        }
      }
    },
    commonUseCases: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          description: { type: 'string' },
          complexity: { type: 'string', enum: ['simple', 'intermediate', 'advanced'] }
        }
      }
    }
  }
}

log(`Analyzing API documentation at ${apiDocs}`)

const apiAnalysis = await agent(
  `Analyze the API documentation and code at:
   - Repo: ${repoPath}
   - API docs: ${apiDocs}

   Focus on: ${focus}

   Extract:
   1. Main API endpoints with methods, parameters, examples
   2. Authentication mechanism and setup
   3. Available SDKs or client libraries
   4. 3-5 common use cases (from simple to advanced)

   Look for:
   - OpenAPI/Swagger specs
   - API reference docs
   - Example code in the repo
   - REST API endpoints and their purposes`,
  {
    phase: 'API Analysis',
    schema: API_ANALYSIS_SCHEMA,
    effort: 'high'
  }
)

if (!apiAnalysis || !apiAnalysis.endpoints) {
  throw new Error('API analysis failed')
}

log(`Found ${apiAnalysis.endpoints.length} endpoints, ${apiAnalysis.commonUseCases.length} use cases`)

// ============================================
// Phase 2: Generate code examples
// ============================================
phase('Code Examples')

const CODE_EXAMPLES_SCHEMA = {
  type: 'object',
  properties: {
    examples: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          description: { type: 'string' },
          language: { type: 'string' },
          code: { type: 'string' },
          explanation: { type: 'string' },
          output: { type: 'string' }
        }
      }
    },
    quickStart: {
      type: 'object',
      properties: {
        setup: { type: 'array', items: { type: 'string' } },
        firstCall: { type: 'string' },
        validation: { type: 'string' }
      }
    }
  }
}

log('Generating code examples')

const codeExamples = await agent(
  `Based on this API analysis:
   ${JSON.stringify(apiAnalysis, null, 2)}

   Generate 3-4 practical code examples:
   1. Quick Start (5 lines): Minimal working example
   2. Basic Use Case: Common operation (10-15 lines)
   3. Intermediate: Multiple API calls or data handling (20-30 lines)
   4. Advanced: Real-world scenario (if applicable)

   For each example:
   - Write clean, production-ready code (Python or JavaScript preferred)
   - Add comments explaining key lines
   - Show expected output
   - Include error handling

   Style: Clear, idiomatic code that developers can copy-paste and modify.`,
  {
    phase: 'Code Examples',
    schema: CODE_EXAMPLES_SCHEMA,
    effort: 'high'
  }
)

if (!codeExamples || !codeExamples.examples) {
  throw new Error('Code example generation failed')
}

log(`Generated ${codeExamples.examples.length} code examples`)

// ============================================
// Phase 3: Build and record demos
// ============================================
phase('Demo Build')

const DEMO_SCHEMA = {
  type: 'object',
  properties: {
    demos: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          exampleName: { type: 'string' },
          setupVideoPath: { type: 'string' },
          codeVideoPath: { type: 'string' },
          executionVideoPath: { type: 'string' },
          success: { type: 'boolean' },
          duration: { type: 'number' }
        }
      }
    }
  }
}

log('Building and recording code demos')

const demos = await agent(
  `Create and record working demos for these examples:
   ${JSON.stringify(codeExamples.examples, null, 2)}

   For each example:
   1. Setup phase:
      - Show terminal installing dependencies
      - Create project structure
      - Record with asciinema or terminal recording

   2. Coding phase:
      - Open code editor (VS Code or terminal editor)
      - Type out the code (with syntax highlighting)
      - Use screen recording, show cursor and typing
      - Add brief pauses at key lines

   3. Execution phase:
      - Run the code
      - Show output (success or error handling)
      - Highlight important results

   Record at good resolution (1920x1080).
   Save each phase as separate clip for easier editing.

   If API server needs to be running, start it first.`,
  {
    phase: 'Demo Build',
    schema: DEMO_SCHEMA,
    effort: 'medium'
  }
)

if (!demos || !demos.demos) {
  throw new Error('Demo recording failed')
}

log(`Recorded ${demos.demos.length} code demonstrations`)

// ============================================
// Phase 4: Technical narration
// ============================================
phase('Explanation')

const DEV_NARRATION_SCHEMA = {
  type: 'object',
  properties: {
    intro: {
      type: 'object',
      properties: {
        text: { type: 'string' },
        audioPath: { type: 'string' }
      }
    },
    examples: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          exampleName: { type: 'string' },
          setupNarration: { type: 'string' },
          codeNarration: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                lineReference: { type: 'string' },
                explanation: { type: 'string' },
                audioPath: { type: 'string' }
              }
            }
          },
          executionNarration: { type: 'string' },
          audioPath: { type: 'string' }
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

log('Generating technical explanations')

const devNarration = await agent(
  `Generate technical narration for these developer examples:

   Code examples: ${JSON.stringify(codeExamples.examples, null, 2)}

   Create narration for:
   1. Intro (15s): What we'll build, prerequisites, value proposition

   2. For each example:
      - Setup: "We start by installing X and setting up Y"
      - Code walkthrough: Line-by-line or block-by-block explanation
        * Focus on WHY, not just WHAT
        * Point out best practices
        * Mention common pitfalls
      - Execution: "When we run this, notice that..."

   3. Outro (10s): Next steps, resources, where to get help

   Language: ${lang === 'zh' ? 'Chinese (technical but clear)' : 'English'}
   Style: Expert developer explaining to another developer
          - Use precise technical terms
          - Be concise but thorough
          - Focus on understanding, not just syntax

   Generate audio files with OpenAI TTS (use 'onyx' voice for technical content).`,
  {
    phase: 'Explanation',
    schema: DEV_NARRATION_SCHEMA,
    effort: 'high'
  }
)

if (!devNarration) {
  throw new Error('Narration generation failed')
}

log(`Technical narration complete for ${devNarration.examples.length} examples`)

// ============================================
// Phase 5: Compose with code highlighting
// ============================================
phase('Final Edit')

const DEV_VIDEO_SCHEMA = {
  type: 'object',
  properties: {
    outputPath: { type: 'string' },
    duration: { type: 'number' },
    segments: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          title: { type: 'string' },
          timestamp: { type: 'number' },
          type: { type: 'string' }
        }
      }
    },
    fileSize: { type: 'string' },
    success: { type: 'boolean' }
  }
}

log('Composing developer tutorial video')

const finalVideo = await agent(
  `Compose the developer integration tutorial:

   Demo recordings: ${JSON.stringify(demos.demos)}
   Narration: ${JSON.stringify(devNarration)}
   Output: ${outputPath}

   Composition steps:
   1. Title card (5s): "Developer Integration Guide: ${focus}"

   2. For each example:
      a. Section header card (2s): Example name and description
      b. Setup video + narration
      c. Code walkthrough:
         - Show code with syntax highlighting
         - Zoom in on important lines (when narrating them)
         - Use callout boxes for key concepts
         - Highlight code blocks being discussed (colored border)
      d. Execution + results
      e. Transition (1s fade)

   3. Outro card (8s): Resources, documentation links, GitHub repo

   Technical details:
   - Add code syntax highlighting if not already present
   - Use monospace font for code
   - Add line numbers for reference
   - Picture-in-picture: code (main) + terminal output (corner)
   - Burn in subtitles for technical terms

   FFmpeg + editing:
   - H.264, 1080p, 30fps
   - Clear audio mix (code typing sounds low, narration clear)
   - Add chapter markers for each example

   Return video details with segment timestamps.`,
  {
    phase: 'Final Edit',
    schema: DEV_VIDEO_SCHEMA,
    effort: 'low'
  }
)

if (!finalVideo || !finalVideo.success) {
  throw new Error('Final video composition failed')
}

log(`Developer tutorial video complete: ${finalVideo.outputPath}`)

return {
  success: true,
  video: finalVideo.outputPath,
  duration: finalVideo.duration,
  segments: finalVideo.segments,
  fileSize: finalVideo.fileSize,
  metadata: {
    focus: focus,
    examplesCount: codeExamples.examples.length,
    endpoints: apiAnalysis.endpoints.length,
    languages: [...new Set(codeExamples.examples.map(e => e.language))],
    language: lang,
    scenario: 'developer'
  },
  summary: `Generated developer integration tutorial:
- Focus: ${focus}
- ${codeExamples.examples.length} code examples (${[...new Set(codeExamples.examples.map(e => e.language))].join(', ')})
- ${apiAnalysis.endpoints.length} API endpoints covered
- ${Math.round(finalVideo.duration / 60)} minutes total
- Output: ${finalVideo.outputPath}

Examples:
${codeExamples.examples.map((ex, i) => `${i + 1}. ${ex.name} - ${ex.description}`).join('\n')}`
}