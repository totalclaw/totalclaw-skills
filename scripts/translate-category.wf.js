export const meta = {
  name: 'translate-category',
  description: 'Bilingual EN->ZH translation for one category: discover untranslated SKILL.md/README.md, fan out batches with retry',
  phases: [
    { title: 'Discover', detail: 'find untranslated files in the category' },
    { title: 'Translate', detail: 'batches of files, with retry on rate-limit' },
  ],
}

let A = args
if (typeof A === 'string') {
  try { A = JSON.parse(A) } catch (e) { A = { category: A } }
}
A = A || {}
const BASE = A.base || '/Users/mac02/Desktop/work/new-work/totalclaw-skills'
const CATEGORY = A.category
const BATCH = A.batchSize || 6
const MAX_ROUNDS = A.maxRounds || 6
if (!CATEGORY) throw new Error('args.category is required')
// grepTarget: shell path/glob the discovery grep recurses (defaults to the whole category dir).
// Use to shard a huge category, e.g. ".../operations/openclaw-master-skills/skills/"[a]*
const GREP_TARGET = A.grepTarget || `"${BASE}/${CATEGORY}"`
const LABEL = A.label || CATEGORY

const MARKER = '## 中文说明'

function chunk(arr, n) {
  const out = []
  for (let i = 0; i < arr.length; i += n) out.push(arr.slice(i, i + n))
  return out
}
function isFail(s) {
  return s == null || (typeof s === 'string' && /(API Error|Rate limited|limiting requests|without calling|Usage Policy|cyber-related)/i.test(s))
}

const DISCOVER_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['files'],
  properties: {
    files: { type: 'array', items: { type: 'string' }, description: 'relative paths (from repo root) of files still needing translation' },
  },
}

const discoverPrompt = `Use Bash to list files under ${GREP_TARGET} that still need translation, then return them as structured output.

Run exactly:

  grep -rL --include=SKILL.md --include=README.md $'${MARKER}' ${GREP_TARGET} | sed 's#^${BASE}/##'

- grep -L lists files NOT containing the marker "${MARKER}" (i.e. not yet translated).
- The sed makes paths relative to the repo root (e.g. "${CATEGORY}/foo/SKILL.md").
- If the command errors or returns nothing, return {"files": []}.
You MUST call the StructuredOutput tool with the full list. Return ONLY the structured list.`

phase('Discover')
let disc = null
for (let attempt = 1; attempt <= 3 && !disc; attempt++) {
  try {
    disc = await agent(discoverPrompt, { schema: DISCOVER_SCHEMA, phase: 'Discover', label: `discover:${LABEL}#${attempt}` })
  } catch (e) {
    log(`discover attempt ${attempt} failed: ${String(e).slice(0, 120)}`)
  }
}
if (!disc) return { category: CATEGORY, error: 'discovery failed after retries' }

const files = (disc.files || []).filter((f) => f && (f.endsWith('SKILL.md') || f.endsWith('README.md')))
log(`${CATEGORY}: ${files.length} files to translate`)
if (files.length === 0) return { category: CATEGORY, translated: 0, batches: 0 }

const allBatches = chunk(files, BATCH)

const translatePromptFor = (batch) => `You are a professional English->Simplified-Chinese technical translator working on a skills repository (markdown files).

Translate EACH of the following files (absolute paths), one by one:
${batch.map((f) => `- ${BASE}/${f}`).join('\n')}

For EACH file:
1. Read the file with the Read tool.
2. If it ALREADY contains a line "${MARKER}", SKIP it (already translated).
3. Otherwise rewrite it using the BILINGUAL FORMAT below and Write it back to the SAME path.

BILINGUAL FORMAT:
A. YAML frontmatter (between the first pair of '---', SKILL.md only):
   - Keep ALL fields and their order.
   - If 'description:' is English, translate it to natural Simplified Chinese IN PLACE (Chinese only). Preserve block-scalar style ('description: |') and indentation.
   - If 'description:' is already Chinese, leave it unchanged.
   - Leave 'name:', 'homepage:', 'metadata:', and all other fields EXACTLY unchanged.
B. Body (whole document for README.md):
   - Keep the ENTIRE original English content exactly as-is.
   - Then append:
       (blank line)
       ---
       (blank line)
       ${MARKER}
       (blank line)
       <full Simplified-Chinese translation of the body, mirroring heading structure/order>

TRANSLATE ONLY natural-language prose:
- DO translate: sentences, headings/section titles, list item descriptions, prose table labels.
- DO NOT translate or alter: fenced code blocks and contents, inline code (backticks), shell commands, URLs, API endpoints, file paths, env var names, JSON/YAML keys, parameter/field/function/variable names, naming templates (e.g. BP_<Thing>, /Game/Systems/<Name>/). Keep these byte-for-byte identical.
- Keep all Markdown formatting, links, emojis intact. Natural, fluent 简体中文.

Keep output terse. After all files, return one line: "<n> translated, <m> skipped".`

phase('Translate')
let pending = allBatches.map((b, i) => ({ b, i }))
const status = new Array(allBatches.length)
let round = 0
while (pending.length && round < MAX_ROUNDS) {
  round++
  log(`${LABEL} round ${round}: ${pending.length}/${allBatches.length} batches`)
  const res = await parallel(
    pending.map(({ b, i }) => () =>
      agent(translatePromptFor(b), { phase: 'Translate', label: `${LABEL}:b${i + 1}` })
    )
  )
  const next = []
  res.forEach((s, k) => {
    const item = pending[k]
    status[item.i] = s
    if (isFail(s)) next.push(item)
  })
  pending = next
}

const failed = pending.length
return {
  category: CATEGORY,
  files: files.length,
  batches: allBatches.length,
  rounds: round,
  failedBatches: failed,
}
