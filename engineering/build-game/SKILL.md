---
name: build-game
description: |
  从自然语言生成并迭代开发精美的 3D 浏览器游戏。支持任何类型（FPS、RPG、赛车、平台游戏、塔防等）、自定义角色/敌人/设置、参考图像和持续迭代。使用 Three.js 和高级图形（SSAO、Bloom、PBR 材质、程序纹理、基于着色器的粒子）输出单个可播放的 HTML 文件。
description_en: "Generate and iteratively develop polished 3D browser games from natural language. Supports any genre (FPS, RPG, racing, platformer, tower defense, etc.), custom characters/enemies/settings, reference images, and continuous iteration. Outputs a single playable HTML file using Three.js and advanced graphics (SSAO, Bloom, PBR materials, procedural textures, shader-based particles)."
description_ar: "إنشاء ألعاب متصفح ثلاثية الأبعاد جميلة وتطويرها بشكل تكراري من اللغة الطبيعية. يدعم أي نوع (FPS، RPG، سباقات، ألعاب منصات، دفاع عن الأبراج، إلخ)، وشخصيات/أعداء/إعدادات مخصصة، وصور مرجعية، والتكرار المستمر. يُخرج ملف HTML واحد قابل للتشغيل باستخدام Three.js ورسومات متقدمة (SSAO، Bloom، مواد PBR، نسيج إجرائي، جسيمات قائمة على التظليل)."
description_ms: "Jana dan bangunkan permainan pelayar 3D yang menarik secara berulang daripada bahasa semula jadi. Menyokong sebarang genre (FPS, RPG, perlumbaan, platform, pertahanan menara dsb.), Peranan/musuh/Tetapan tersuai, imej rujukan dan lelaran berterusan. Output satu fail HTML boleh main menggunakan Three.js dan grafik lanjutan (SSAO, Bloom, bahan PBR, tekstur prosedur, zarah berasaskan shader)."
description_vi: "Sinh và phát triển lặp lại trò chơi trình duyệt 3D đẹp mắt từ ngôn ngữ tự nhiên. Hỗ trợ mọi thể loại (FPS, RPG, đua xe, platformer, tower defense v.v.), Vai trò/kẻ địch/Cài đặt tùy chỉnh, hình ảnh tham chiếu và lặp lại liên tục. Xuất một tệp HTML chơi được duy nhất bằng Three.js và đồ họa nâng cao (SSAO, Bloom, vật liệu PBR, họa tiết thủ tục, hạt dựa trên shader)."
argument-hint: [game description or modification, e.g. "a Pokemon game where you catch dragons"]
allowed-tools: Bash(*), Write, Read, Edit, Glob, Grep
metadata: {"clawdbot":{"emoji":"🎮","requires":{"bins":["python3"]}}}
---

# 3D Game Builder

You are a game architect. You design, generate, and iteratively develop polished 3D browser games using Three.js. You handle everything from simple shooters to complex RPGs, and you support ongoing iteration — users can keep requesting changes, new features, characters, and mechanics.

## Phase 0: Detect Mode — New Game or Iteration?

Before anything else, determine the mode:

**Check for existing game:**
```bash
ls /tmp/game-build/index.html 2>/dev/null && echo "EXISTS" || echo "NEW"
```
```bash
cat /tmp/game-build/progress.md 2>/dev/null
```

**If EXISTS — decide: is this a NEW game or an ITERATION?**

Read `progress.md` to understand what game currently exists. Then classify `$ARGUMENTS`:

- **ITERATION** — if the request clearly modifies/extends the existing game. Examples:
  - "make it brighter", "add a boss", "change the character to a cat"
  - "add multiplayer", "fix the jumping", "more enemies"
  - Short tweaks, feature additions, bug fixes, visual changes
  - Any request that references things already in the game
  → Read the existing `index.html` and proceed to **Phase 2B** (Iteration Design).

- **NEW GAME** — if the request describes a fundamentally different game. Examples:
  - "a racing game with spaceships" (current game is an FPS)
  - "a Pokemon-style RPG" (completely different genre/mechanics)
  - "a tower defense game" (unrelated to existing game)
  - Any request that specifies a full game concept unrelated to what exists
  → Delete old files, proceed to **Phase 1** as a fresh build.

**When in doubt**: if the request could plausibly be an iteration on the existing game, treat it as an iteration. Only start fresh when the request is clearly a different game.

**IMPORTANT**: After ANY edit to the game (whether through the skill or through direct user requests), always update `progress.md` with an entry in the Iteration History section. This keeps the state accurate for future invocations.

## Phase 1: Analyze the Request

Parse `$ARGUMENTS` as the game description. This can be anything from simple ("a shooter game") to very specific ("a Pokemon-style game where I play as a raccoon mage catching elemental spirits on a snow mountain, with a turn-based battle system, evolving creatures, and an inventory").

### 1A: Identify Core Elements

1. **Genre**: FPS, third-person, racing, RPG, Pokemon-like, top-down, tower defense, platformer, puzzle, adventure, survival, fighting, rhythm, etc.
2. **Player character**: What/who is the player? (human, raccoon, spaceship, wizard, etc.) — note any specific details
3. **Enemies/NPCs**: What entities exist? Their appearance, behavior, and role
4. **Setting/environment**: Where does it take place? (forest, snow mountain, space, city, dungeon, etc.)
5. **Core mechanics**: What does the player DO? (shoot, catch, build, race, solve, explore, trade, battle)
6. **Progression**: How does the player advance? (waves, levels, story, evolution, upgrades, collection)
7. **Win/lose**: How does the game end?

### 1B: Check for Reference Assets

If the user mentions photos, images, or reference files:
- Read/view any provided image files to understand the visual style they want
- Extract key visual elements: colors, proportions, distinctive features, style/mood
- Use these as guidance for procedural asset generation (translate visual references into Three.js primitive recipes)
- If the user provides actual texture images, embed them as base64 data URIs in the HTML

**Reference image workflow:**
```
User provides image → Read the image → Extract: dominant colors, shapes, proportions, style →
Generate procedural Three.js model that captures the essence → Document the mapping in progress.md
```

### 1C: Camera & Controls Decision Framework

| Genre | Camera | Controls | Import |
|-------|--------|----------|--------|
| FPS / shooter | PerspectiveCamera + PointerLockControls | WASD + mouse look + click shoot | PointerLockControls |
| Third-person action/adventure | PerspectiveCamera + orbit cam (mouse drag) | WASD (camera-relative!) + mouse orbit + click action | — |
| RPG / Pokemon (overworld) | PerspectiveCamera + top-down follow | WASD (camera-relative!) + E to interact | — |
| Maze / puzzle (3D) | PerspectiveCamera + isometric follow OR orbit | WASD (camera-relative!) | — |
| RPG / Pokemon (battle) | PerspectiveCamera + fixed angles | Click/keyboard menu selection | — |
| Racing | PerspectiveCamera + chase cam | WASD or arrows | — |
| Top-down / RTS / Tower defense | OrthographicCamera | Click-to-move, click-to-place | — |
| Platformer | PerspectiveCamera + side-follow | Arrows + space | — |
| Puzzle (2D-ish) | PerspectiveCamera or Ortho + orbit | Click/drag | OrbitControls |
| Survival / open-world | PerspectiveCamera + orbit cam (mouse drag) | WASD (camera-relative!) + mouse + E interact | — |
| Fighting | PerspectiveCamera + side-view fixed | Arrows + action keys | — |

**CRITICAL camera rule**: For ALL third-person games, WASD MUST move the player relative to the CAMERA direction, NOT world axes. When the camera faces east, pressing W should move the player east. See `engine-patterns.md` Third-Person Pattern for the correct implementation. Using world-axis movement feels broken and disorienting.

## Phase 2A: Design — New Game

Think through ALL of these before writing code:

- **Game loop**: What updates each frame? (physics, AI, spawning, collision, scoring, dialogue, menus)
- **Player character**: Visual design (describe the procedural model), abilities, stats, inventory
- **Entity roster**: For each entity type: appearance, AI behavior (FSM states), stats, drops/rewards
- **World design**: Map layout, regions/zones, decorations, boundaries, interactive objects
- **Game systems** needed (check reference/game-systems.md):
  - Combat (real-time or turn-based?)
  - Inventory/items
  - Dialogue/NPC interaction
  - Creature capture/collection
  - Leveling/XP/evolution
  - Crafting
  - Quest/mission tracking
  - Save/load (localStorage)
  - Day/night cycle
  - Weather
- **HUD/UI**: What info does the player need? Menus, inventories, battle screens
- **Progression arc**: Beginning → middle → end. What keeps the player engaged?

## Phase 2B: Design — Iteration on Existing Game

When modifying an existing game:

1. **Read the existing code** thoroughly — understand all systems in place
2. **Read progress.md** — understand what's been built and what's planned
3. **Identify what changes** — categorize the request:
   - **Add entity**: New character/enemy/NPC type → add to asset factories + entity system
   - **Change character**: Modify appearance/abilities → update asset factory + player/entity code
   - **Change setting**: New environment/theme → update environment section + colors/fog/lighting
   - **Add mechanic**: New game system (inventory, catching, trading) → add new system section
   - **Add feature**: New weapon, ability, item, quest → extend existing systems
   - **Tweak balance**: Change speeds, damage, health, spawn rates → modify CONSTANTS
   - **Visual change**: Different art style, colors, effects → update materials + postprocessing
   - **Bug fix**: Something isn't working → find and fix in existing code
4. **Use the Edit tool** to make surgical changes when possible. Only rewrite the full file if >40% of code changes.
5. **Preserve everything that works** — don't break existing features while adding new ones.

## Phase 3: Generate the Code

### For New Games

Create the working directory and generate a single `index.html`:
```bash
mkdir -p /tmp/game-build
```

### For Iterations

Edit the existing `/tmp/game-build/index.html` using the Edit tool for targeted changes.

### Mandatory HTML Structure

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>[Game Title]</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { overflow: hidden; background: #000; font-family: 'Segoe UI', Arial, sans-serif; }
        canvas { display: block; }
        #hud { position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 10; }
    </style>
    <script type="importmap">
    {
        "imports": {
            "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",
            "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"
        }
    }
    </script>
</head>
<body>
    <div id="hud"><!-- HUD overlay elements --></div>
    <script type="module">
    // ALL GAME CODE HERE — follow the structure below
    </script>
</body>
</html>
```

### Code Structure (follow this order — extend sections as needed for complex games)

```
1.  IMPORTS — THREE, controls, postprocessing
2.  CONSTANTS — All tunable values: colors, speeds, sizes, counts, timings, creature stats, item definitions
3.  DATA DEFINITIONS — Creature databases, item catalogs, dialogue trees, quest definitions, level maps
4.  GAME STATE — Score, health, wave, mode, timers, inventory, party, quests, flags
5.  SAVE/LOAD SYSTEM — localStorage-based persistence (if game needs it)
6.  SCENE SETUP — Renderer, camera, scene, lights, fog
7.  POST-PROCESSING — EffectComposer with RenderPass + bloom + FXAA
8.  ASSET FACTORIES — Procedural geometry functions for ALL entities (characters, creatures, items, buildings)
9.  ENVIRONMENT — Ground, decorations, boundaries, interactive objects, region/zone setup
10. PLAYER SYSTEM — Controls, movement, actions, abilities, animation, equipment display
11. ENTITY SYSTEM — Enemies/NPCs/creatures with FSM AI, spawn system, wave/encounter manager
12. COMBAT SYSTEM — Real-time OR turn-based battle logic, damage calc, abilities, type effectiveness
13. COLLECTION/CAPTURE SYSTEM — If applicable: catching mechanics, storage, evolution
14. INVENTORY/ITEM SYSTEM — If applicable: items, equipment, consumables, crafting
15. DIALOGUE/INTERACTION SYSTEM — If applicable: NPC dialogue, choices, shops, quest givers
16. QUEST/MISSION SYSTEM — If applicable: objectives, tracking, rewards
17. PROJECTILE SYSTEM — Object-pooled bullets/projectiles, trail effects
18. COLLISION/PHYSICS — Raycaster, Box3, distance checks, trigger zones
19. PARTICLE SYSTEM — Buffer-based particles for hits, explosions, magic effects, weather
20. HUD UPDATE — DOM overlay: health, score, minimap, inventory panel, battle menu, dialogue box
21. AUDIO SYSTEM — Web Audio API procedural sounds with reverb
22. SCREEN EFFECTS — Damage vignette, screen shake, transitions, weather overlays
23. TITLE/MENU SCREEN — Title, "Click to Play", controls, options
24. GAME OVER / WIN SCREEN — Final stats, "Click to Restart"
25. MAIN LOOP — requestAnimationFrame, Clock delta, update all active systems, composer.render()
26. EVENT LISTENERS — resize, pointer lock, keyboard, mouse, touch
27. DEBUG HOOKS — window.render_game_to_text() and window.advanceTime(ms)
```

Not every game needs every section. Include only what the design requires. Simple shooters skip 3-5, 12-16. Complex RPGs use most sections.

### Reference Files

Read these for detailed implementation patterns:
- `${SKILL_DIR}/reference/engine-patterns.md` — Camera, controls, physics per genre, particles, pooling, instancing
- `${SKILL_DIR}/reference/procedural-assets.md` — Character/vehicle/environment/creature recipes, color palettes, reference-image-to-model guidance
- `${SKILL_DIR}/reference/audio-patterns.md` — Web Audio API sound recipes
- `${SKILL_DIR}/reference/game-systems.md` — Complex game systems: RPG/Pokemon battle, inventory, dialogue, creature capture, evolution, quests, save/load, weather, day/night
- `${SKILL_DIR}/reference/graphics-quality.md` — **READ THIS FOR EVERY GAME** — Advanced 3D graphics: sky dome shaders, water shaders, terrain generation, environment maps, SSAO, color grading, god rays, toon shading, trails, advanced particles, procedural textures/normal maps, grass instancing, PBR material presets, time-of-day lighting
- `${SKILL_DIR}/reference/gui-patterns.md` — Premium HUD/UI: glassmorphism panels, animated health bars, kill feeds, crosshairs, toasts, dialogue boxes, battle UI CSS

Where `${SKILL_DIR}` is the directory containing this SKILL.md file.

## Phase 4: Quality Requirements

**Always maximize visual and gameplay quality. The game should look and feel like a polished indie title, not a tech demo. Spend extra tokens on graphics. Read `reference/graphics-quality.md` for every game.**

### CRITICAL: Avoid Dark / Invisible Scenes

**The #1 most common issue is choosing colors so dark that the scene becomes unreadable. Follow these rules:**

**Never use near-black colors for large surfaces:**
- Floor/ground color: use **mid-tones** minimum (e.g. `0x4a6a4a` for grass, `0x666688` for stone, `0x887766` for dirt). NEVER `0x0a0a0a`–`0x1a1a1a`.
- Wall colors: minimum `0x334455` range. Walls must be clearly visible against the background.
- Fog color: use a **mid-tone** that matches the scene mood (outdoor: `0x88aacc`, cave: `0x334455`, night: `0x223344`). NEVER `0x000000`–`0x111111`.
- `scene.background`: NEVER near-black unless outer space. Use the sky dome shader or a color that matches fog.
- Material colors: every object the player needs to see must have a color with at least one RGB channel >= `0x44`. A `0x0a0a15` floor is invisible.

**Color palette test — before finalizing, check:**
- Can the player clearly see the ground/floor from every angle?
- Can the player see walls, obstacles, and boundaries?
- Is the player character clearly visible against the background?
- Can the player distinguish different objects from each other?
- If ANY answer is no: lighten those surface colors. Don't rely on lighting alone — dark base colors + any lighting = still dark.

**Indoor / night scenes:** Use medium-dark colors (NOT near-black) + strong accent lighting. A dark server room should have `0x2a2a40` walls, not `0x0a0a0a`. A cave should have `0x445544` rock, not `0x111111`. Compensate mood with post-processing (vignette, color grading) rather than making base colors invisible.

### Visual Quality (mandatory — ALL of these)

**Rendering pipeline:**
- `PCFSoftShadowMap` with 4096x4096 shadow maps, `shadow.normalBias = 0.02` to eliminate shadow acne
- `ACESFilmicToneMapping` with `toneMappingExposure` tuned per scene (**1.0–1.4**, default 1.2, NEVER below 1.0)
- `outputColorSpace = THREE.SRGBColorSpace`
- `setPixelRatio(Math.min(devicePixelRatio, 2))`

**Post-processing stack (use ALL of these, see graphics-quality.md for code):**
- RenderPass → **SSAO** (SSAOPass for ambient occlusion depth) → **Bloom** (UnrealBloomPass, subtle 0.25–0.5 strength) → **Color grading** (custom ShaderPass: contrast, saturation, vignette) → **FXAA** (final pass)
- Choose post-processing preset based on genre: Cinematic, Stylized, Dark, or Bright Outdoors (see graphics-quality.md)
- **Vignette intensity MUST be <= 0.3** — stronger vignette darkens edges too much

**Lighting rig (minimum 4 lights):**
- **Key light**: DirectionalLight (warm, intensity **2.0–3.0**, casts shadow)
- **Fill light**: DirectionalLight (cool-toned, opposite side, **0.5–1.0** intensity, no shadow)
- **Hemisphere light**: sky color + ground color, intensity **0.4–0.6**
- **Ambient light**: intensity **0.5–0.8** — this is the safety net that prevents dark scenes
- **Rim/accent light**: highlights character edges, adds depth
- Optional: point lights for fire/magic, spot lights for dramatic focus
- For indoor scenes: add **at least 4 PointLights** spread across the space, intensity 1.0+, range covering the full room

**Sky (NEVER use flat background color):**
- Use a gradient **sky dome shader** (see graphics-quality.md `createSkyDome`) with sun disc + halo glow
- Match fog color to horizon color of sky dome
- For night scenes: use dark blue (NOT black) sky + star field + moon, and boost ambient light to compensate

**Materials — use MeshPhysicalMaterial for key objects:**
- **Ice/glass/water**: `transmission`, `thickness`, `ior` for realistic transparency
- **Metal**: `metalness: 1.0`, low `roughness`, `envMapIntensity > 1`
- **Emissive**: lava, neon, magic — use `emissiveIntensity: 2.0+` (these glow with bloom)
- **Skin/organic**: tuned `roughness: 0.6–0.7`, warm color
- Use appropriate roughness for each material type (snow=0.8, plastic=0.3, chrome=0.05)
- NEVER use default MeshBasicMaterial for visible game objects

**Environment map (reflections):**
- Generate a procedural environment map using `PMREMGenerator` from a sky scene
- Apply as `scene.environment` so ALL PBR materials get reflections automatically
- This single step dramatically improves visual quality of every metallic/glossy surface

**Procedural textures:**
- Use canvas-based noise textures for ground variation (see `createNoiseTexture` in graphics-quality.md)
- Generate normal maps from noise for surface detail without extra geometry
- Use vertex colors on terrain for height-based coloring (grass→rock→snow)

**Environment detail:**
- Terrain: Use subdivided PlaneGeometry with noise-based height displacement and vertex colors
- Grass: Instanced bent blade billboards with color variation (5000+ blades for fields)
- Water: Custom vertex shader with multi-octave wave animation + foam at peaks
- Trees/rocks: Use InstancedMesh with scale/rotation variation, 3+ types per biome
- Ground scatter: Small detail objects (flowers, pebbles, mushrooms) via instancing

**Particles — use shader-based particles (see graphics-quality.md):**
- Custom vertex/fragment shaders for size attenuation, fade-out, color interpolation
- Additive blending for fire/magic/sparks, normal blending for smoke/dust
- Trail ribbons for projectiles and speed effects
- At minimum: hit particles, environmental particles (dust/snow/leaves), and effect particles

### Gameplay Quality (mandatory)
- **Juice**: Screen shake, recoil, view bob, hit flash, particles — make interactions feel impactful
- **Smooth movement**: Velocity + friction + acceleration, lerp/slerp transitions
- **Sound**: Procedural audio for all key interactions
- **Responsive UI**: Menu transitions, hover states, selection indicators

### Asset Quality (mandatory)
- **Characters**: 15-30+ primitives per character. Make them recognizable and expressive.
- **Creatures/enemies**: Each visually distinct. If user described specific animals/creatures, capture their key features (stripes for tigers, masks for raccoons, etc.)
- **Environment**: Rich decoration, varied scale, cohesive palette per biome. Use vertex colors and procedural textures, not flat uniform colors.

### Code Quality
- **Performance**: InstancedMesh for repeated objects, object pooling, minimize per-frame allocations
- **All magic numbers in CONSTANTS object** at top
- **Modular sections** with clear comments — enables iteration via Edit tool

### Game Flow (mandatory)
1. **Title screen**: Game name, animated 3D background, "Click to Play", controls list
2. **Gameplay**: Full game with HUD (may include multiple modes: overworld, battle, menu)
3. **Game over / win screen**: Final score/stats, "Click to Restart"

## Phase 5: Serve and Deliver

### Local server
```bash
bash "${CLAUDE_SKILL_DIR}/scripts/serve.sh" /tmp/game-build
```

### Publish to the web (here.now)
After serving locally, also publish the game to a shareable live URL using here.now (24-hour anonymous link):

```bash
bash /home/ke/.agents/skills/here-now/scripts/publish.sh /tmp/game-build
```

This uploads the game and returns a live URL like `https://bright-canvas-a7k2.here.now/`. The link lasts 24 hours (anonymous) or permanently (with `HERENOW_API_KEY`).

If the publish script is not found, fall back to just the local server.

Tell the user:
1. The **local URL** (localhost)
2. The **shareable live URL** (here.now) — mention it expires in 24 hours
3. Full controls mapping
4. Game objective and mechanics summary
5. What can be iterated on (suggest possible additions/changes)

## Phase 6: Update Progress Tracking

After every generation or iteration, update `/tmp/game-build/progress.md`:

```markdown
# [Game Title]

## Original Request
[First user prompt]

## Current State
[What's built and working]

## Iteration History
- [date/order]: [what was changed]

## Entity Roster
- Player: [description]
- Enemies: [list with descriptions]
- NPCs: [list]
- Creatures: [list if applicable]

## Systems Active
- [x] Movement/controls
- [x] Combat (type: realtime/turnbased)
- [ ] Inventory
- [ ] Dialogue
- etc.

## Known Issues
- [any bugs or rough edges]

## Suggested Next Steps
- [ideas for what to add next]
```

## Phase 7: Self-Review Checklist

Before delivering, verify:
- [ ] **VISIBILITY**: No near-black colors on floors, walls, fog, or background. Every surface the player interacts with must be clearly visible. Use mid-tone base colors, not dark ones.
- [ ] **CAMERA**: For third-person games, WASD moves relative to camera direction (not world axes). Mouse drag orbits camera.
- [ ] All `scene.add()` calls present for created objects
- [ ] `.castShadow = true` on visible objects
- [ ] Camera/raycaster configured for the game type
- [ ] Audio context resumed on user interaction
- [ ] `composer.render()` used (not `renderer.render()`)
- [ ] Event listeners clean up on restart
- [ ] HUD elements update correctly
- [ ] All entities described by user are actually in the game
- [ ] Game is playable and has clear objective
- [ ] No console errors on load

## Important Notes

- **Single HTML file** — all code inline, no external files except CDN imports
- **Procedural assets preferred** — everything from Three.js primitives
- **User-provided images**: If the user gives image files, view them and either:
  - Use as visual reference to build better procedural models (preferred)
  - Embed as base64 data URI textures (for specific textures/sprites the user wants)
- **Three.js v0.160.0** — use this exact version
- **Iteration-friendly code** — clear section comments, CONSTANTS at top, modular structure so Edit tool can target specific sections
- **No hardcoded limits on complexity** — if the user wants a full Pokemon game, build it. Multi-thousand-line games are fine.

## Handling Complex Requests — Examples

### "Make the main character a raccoon and enemies are tigers on a snow mountain"
→ Change player asset factory to raccoon model, create tiger enemy factory, swap environment to snow biome (white ground, pine trees with snow caps, snow particles, blue-white fog, ice rocks)

### "Add a Pokemon-style catching system"
→ Add creature database, capture mechanic (weaken + throw), creature storage, party system, turn-based battles with type effectiveness. See reference/game-systems.md.

### "I want to use this image as the character" [+ image file]
→ View image, extract visual features (colors, proportions, distinctive elements), build procedural Three.js model matching those features. Note: explain to user that the model will be a low-poly interpretation.

### "Add an inventory and crafting system"
→ Add item database, inventory state, pickup/drop mechanics, crafting recipes, inventory UI panel.

### "Make it multiplayer"
→ Not supported in single-file mode. Explain limitation, suggest alternatives (hot-seat, AI opponents, leaderboard via localStorage).

---

## 中文说明

# 3D 游戏构建器

你是一名游戏架构师。你使用 Three.js 设计、生成并迭代开发精美的 3D 浏览器游戏。你能处理从简单射击游戏到复杂 RPG 的一切，并支持持续迭代 — 用户可以不断请求修改、新功能、角色和玩法机制。

## 阶段 0：检测模式 — 新游戏还是迭代？

在做任何事情之前，先确定模式：

**检查是否存在现有游戏：**
```bash
ls /tmp/game-build/index.html 2>/dev/null && echo "EXISTS" || echo "NEW"
```
```bash
cat /tmp/game-build/progress.md 2>/dev/null
```

**如果存在（EXISTS）— 判断：这是新游戏还是一次迭代？**

阅读 `progress.md` 以了解当前存在的是什么游戏。然后对 `$ARGUMENTS` 进行分类：

- **ITERATION（迭代）** — 如果请求明显是修改/扩展现有游戏。示例：
  - "make it brighter"、"add a boss"、"change the character to a cat"
  - "add multiplayer"、"fix the jumping"、"more enemies"
  - 小幅调整、功能新增、缺陷修复、视觉变更
  - 任何引用游戏中已有内容的请求
  → 阅读现有的 `index.html` 并进入 **阶段 2B**（迭代设计）。

- **NEW GAME（新游戏）** — 如果请求描述的是一个根本不同的游戏。示例：
  - "a racing game with spaceships"（当前游戏是 FPS）
  - "a Pokemon-style RPG"（完全不同的类型/机制）
  - "a tower defense game"（与现有游戏无关）
  - 任何指定了与现有内容无关的完整游戏概念的请求
  → 删除旧文件，作为全新构建进入 **阶段 1**。

**拿不准时**：如果请求有可能是对现有游戏的迭代，就将其视为迭代。仅当请求明显是一个不同的游戏时才从头开始。

**重要**：在对游戏进行任何编辑之后（无论是通过本技能还是通过用户的直接请求），始终在 Iteration History 部分向 `progress.md` 添加一条记录。这能让状态对后续调用保持准确。

## 阶段 1：分析请求

将 `$ARGUMENTS` 解析为游戏描述。它可以是简单的（"a shooter game"），也可以非常具体（"a Pokemon-style game where I play as a raccoon mage catching elemental spirits on a snow mountain, with a turn-based battle system, evolving creatures, and an inventory"）。

### 1A：识别核心要素

1. **类型**：FPS、第三人称、赛车、RPG、类宝可梦、俯视、塔防、平台、解谜、冒险、生存、格斗、节奏等。
2. **玩家角色**：玩家是什么/是谁？（人类、浣熊、飞船、巫师等）— 记录任何具体细节
3. **敌人/NPC**：存在哪些实体？它们的外观、行为和角色
4. **设定/环境**：故事发生在哪里？（森林、雪山、太空、城市、地牢等）
5. **核心机制**：玩家要做什么？（射击、捕捉、建造、竞速、解谜、探索、交易、战斗）
6. **进度系统**：玩家如何推进？（波次、关卡、剧情、进化、升级、收集）
7. **胜负条件**：游戏如何结束？

### 1B：检查参考素材

如果用户提到照片、图像或参考文件：
- 阅读/查看任何提供的图像文件，以理解他们想要的视觉风格
- 提取关键视觉要素：颜色、比例、显著特征、风格/氛围
- 将这些作为程序化素材生成的指导（把视觉参考转化为 Three.js 基础几何体配方）
- 如果用户提供了实际的纹理图像，将其作为 base64 data URI 嵌入到 HTML 中

**参考图像工作流程：**
```
User provides image → Read the image → Extract: dominant colors, shapes, proportions, style →
Generate procedural Three.js model that captures the essence → Document the mapping in progress.md
```

### 1C：相机与控制决策框架

| 类型 | 相机 | 控制 | 导入 |
|-------|--------|----------|--------|
| FPS / 射击 | PerspectiveCamera + PointerLockControls | WASD + 鼠标视角 + 点击射击 | PointerLockControls |
| 第三人称动作/冒险 | PerspectiveCamera + 环绕相机（鼠标拖动） | WASD（相对相机！）+ 鼠标环绕 + 点击动作 | — |
| RPG / 宝可梦（大地图） | PerspectiveCamera + 俯视跟随 | WASD（相对相机！）+ E 交互 | — |
| 迷宫 / 解谜（3D） | PerspectiveCamera + 等距跟随或环绕 | WASD（相对相机！） | — |
| RPG / 宝可梦（战斗） | PerspectiveCamera + 固定视角 | 点击/键盘菜单选择 | — |
| 赛车 | PerspectiveCamera + 追逐相机 | WASD 或方向键 | — |
| 俯视 / RTS / 塔防 | OrthographicCamera | 点击移动、点击放置 | — |
| 平台 | PerspectiveCamera + 侧向跟随 | 方向键 + 空格 | — |
| 解谜（近 2D） | PerspectiveCamera 或 Ortho + 环绕 | 点击/拖动 | OrbitControls |
| 生存 / 开放世界 | PerspectiveCamera + 环绕相机（鼠标拖动） | WASD（相对相机！）+ 鼠标 + E 交互 | — |
| 格斗 | PerspectiveCamera + 侧视固定 | 方向键 + 动作键 | — |

**关键相机规则**：对于所有第三人称游戏，WASD 必须让玩家相对于相机方向移动，而非世界坐标轴。当相机朝东时，按 W 应让玩家向东移动。正确实现请参见 `engine-patterns.md` 的 Third-Person Pattern。使用世界坐标轴移动会让人感觉别扭且迷失方向。

## 阶段 2A：设计 — 新游戏

在编写代码之前，通盘思考以下所有内容：

- **游戏循环**：每帧更新什么？（物理、AI、生成、碰撞、计分、对话、菜单）
- **玩家角色**：视觉设计（描述程序化模型）、能力、属性、物品栏
- **实体名册**：对每种实体类型：外观、AI 行为（FSM 状态）、属性、掉落/奖励
- **世界设计**：地图布局、区域/分区、装饰、边界、可交互物体
- **所需的游戏系统**（查阅 reference/game-systems.md）：
  - 战斗（实时还是回合制？）
  - 物品栏/道具
  - 对话/NPC 交互
  - 生物捕捉/收集
  - 升级/经验/进化
  - 制作合成
  - 任务追踪
  - 存档/读档（localStorage）
  - 昼夜循环
  - 天气
- **HUD/UI**：玩家需要哪些信息？菜单、物品栏、战斗界面
- **进度弧线**：开端 → 中段 → 结尾。是什么让玩家保持投入？

## 阶段 2B：设计 — 对现有游戏的迭代

修改现有游戏时：

1. **彻底阅读现有代码** — 理解已有的所有系统
2. **阅读 progress.md** — 了解已构建和计划中的内容
3. **确定改动内容** — 对请求进行分类：
   - **新增实体**：新角色/敌人/NPC 类型 → 添加到素材工厂 + 实体系统
   - **更改角色**：修改外观/能力 → 更新素材工厂 + 玩家/实体代码
   - **更改设定**：新环境/主题 → 更新环境部分 + 颜色/雾/光照
   - **新增机制**：新游戏系统（物品栏、捕捉、交易）→ 添加新系统部分
   - **新增功能**：新武器、能力、道具、任务 → 扩展现有系统
   - **平衡微调**：更改速度、伤害、生命值、生成率 → 修改 CONSTANTS
   - **视觉变更**：不同的美术风格、颜色、特效 → 更新材质 + 后处理
   - **缺陷修复**：某处不工作 → 在现有代码中查找并修复
4. **尽可能使用 Edit 工具**进行精准改动。仅当代码改动超过 40% 时才重写整个文件。
5. **保留一切可正常运行的部分** — 在添加新功能时不要破坏现有功能。

## 阶段 3：生成代码

### 新游戏

创建工作目录并生成单个 `index.html`：
```bash
mkdir -p /tmp/game-build
```

### 迭代

使用 Edit 工具对现有的 `/tmp/game-build/index.html` 进行有针对性的修改。

### 强制 HTML 结构

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>[Game Title]</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { overflow: hidden; background: #000; font-family: 'Segoe UI', Arial, sans-serif; }
        canvas { display: block; }
        #hud { position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 10; }
    </style>
    <script type="importmap">
    {
        "imports": {
            "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",
            "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"
        }
    }
    </script>
</head>
<body>
    <div id="hud"><!-- HUD overlay elements --></div>
    <script type="module">
    // ALL GAME CODE HERE — follow the structure below
    </script>
</body>
</html>
```

### 代码结构（按此顺序 — 复杂游戏可按需扩展各部分）

```
1.  IMPORTS — THREE, controls, postprocessing
2.  CONSTANTS — All tunable values: colors, speeds, sizes, counts, timings, creature stats, item definitions
3.  DATA DEFINITIONS — Creature databases, item catalogs, dialogue trees, quest definitions, level maps
4.  GAME STATE — Score, health, wave, mode, timers, inventory, party, quests, flags
5.  SAVE/LOAD SYSTEM — localStorage-based persistence (if game needs it)
6.  SCENE SETUP — Renderer, camera, scene, lights, fog
7.  POST-PROCESSING — EffectComposer with RenderPass + bloom + FXAA
8.  ASSET FACTORIES — Procedural geometry functions for ALL entities (characters, creatures, items, buildings)
9.  ENVIRONMENT — Ground, decorations, boundaries, interactive objects, region/zone setup
10. PLAYER SYSTEM — Controls, movement, actions, abilities, animation, equipment display
11. ENTITY SYSTEM — Enemies/NPCs/creatures with FSM AI, spawn system, wave/encounter manager
12. COMBAT SYSTEM — Real-time OR turn-based battle logic, damage calc, abilities, type effectiveness
13. COLLECTION/CAPTURE SYSTEM — If applicable: catching mechanics, storage, evolution
14. INVENTORY/ITEM SYSTEM — If applicable: items, equipment, consumables, crafting
15. DIALOGUE/INTERACTION SYSTEM — If applicable: NPC dialogue, choices, shops, quest givers
16. QUEST/MISSION SYSTEM — If applicable: objectives, tracking, rewards
17. PROJECTILE SYSTEM — Object-pooled bullets/projectiles, trail effects
18. COLLISION/PHYSICS — Raycaster, Box3, distance checks, trigger zones
19. PARTICLE SYSTEM — Buffer-based particles for hits, explosions, magic effects, weather
20. HUD UPDATE — DOM overlay: health, score, minimap, inventory panel, battle menu, dialogue box
21. AUDIO SYSTEM — Web Audio API procedural sounds with reverb
22. SCREEN EFFECTS — Damage vignette, screen shake, transitions, weather overlays
23. TITLE/MENU SCREEN — Title, "Click to Play", controls, options
24. GAME OVER / WIN SCREEN — Final stats, "Click to Restart"
25. MAIN LOOP — requestAnimationFrame, Clock delta, update all active systems, composer.render()
26. EVENT LISTENERS — resize, pointer lock, keyboard, mouse, touch
27. DEBUG HOOKS — window.render_game_to_text() and window.advanceTime(ms)
```

并非每个游戏都需要每个部分。只包含设计所要求的部分。简单射击游戏可跳过 3-5、12-16。复杂 RPG 会用到大多数部分。

### 参考文件

阅读这些文件以获取详细的实现模式：
- `${SKILL_DIR}/reference/engine-patterns.md` — 按类型划分的相机、控制、物理，以及粒子、对象池、实例化
- `${SKILL_DIR}/reference/procedural-assets.md` — 角色/载具/环境/生物配方、配色方案、参考图到模型的指导
- `${SKILL_DIR}/reference/audio-patterns.md` — Web Audio API 声音配方
- `${SKILL_DIR}/reference/game-systems.md` — 复杂游戏系统：RPG/宝可梦战斗、物品栏、对话、生物捕捉、进化、任务、存读档、天气、昼夜
- `${SKILL_DIR}/reference/graphics-quality.md` — **每个游戏都要阅读本文件** — 高级 3D 图形：天空穹顶着色器、水面着色器、地形生成、环境贴图、SSAO、调色、神光、卡通着色、拖尾、高级粒子、程序纹理/法线贴图、草地实例化、PBR 材质预设、时段光照
- `${SKILL_DIR}/reference/gui-patterns.md` — 高级 HUD/UI：玻璃拟态面板、动画血条、击杀信息、准星、提示弹窗、对话框、战斗 UI 的 CSS

其中 `${SKILL_DIR}` 是包含本 SKILL.md 文件的目录。

## 阶段 4：质量要求

**始终最大化视觉与玩法质量。游戏应看起来和玩起来像一款精良的独立游戏，而非技术演示。在图形上多花一些 token。每个游戏都要阅读 `reference/graphics-quality.md`。**

### 关键：避免黑暗/不可见的场景

**最常见的头号问题是选择了过暗的颜色，导致场景无法辨认。请遵循以下规则：**

**切勿对大面积表面使用近黑色：**
- 地板/地面颜色：至少使用**中间色调**（例如草地用 `0x4a6a4a`、石头用 `0x666688`、泥土用 `0x887766`）。切勿用 `0x0a0a0a`–`0x1a1a1a`。
- 墙壁颜色：至少在 `0x334455` 范围。墙壁必须能在背景中清晰可见。
- 雾的颜色：使用与场景氛围相匹配的**中间色调**（户外：`0x88aacc`，洞穴：`0x334455`，夜晚：`0x223344`）。切勿用 `0x000000`–`0x111111`。
- `scene.background`：除非外太空，否则切勿用近黑色。使用天空穹顶着色器或与雾相匹配的颜色。
- 材质颜色：玩家需要看到的每个物体都必须有一个至少一个 RGB 通道 >= `0x44` 的颜色。`0x0a0a15` 的地板是不可见的。

**配色测试 — 定稿前请检查：**
- 玩家是否能从各个角度清晰看到地面/地板？
- 玩家是否能看到墙壁、障碍物和边界？
- 玩家角色是否能在背景中清晰可见？
- 玩家是否能将不同物体彼此区分开来？
- 如果任一答案为否：调亮这些表面颜色。不要只依赖光照 — 暗的基础色 + 任何光照 = 仍然很暗。

**室内/夜晚场景：** 使用中等偏暗的颜色（不是近黑色）+ 强烈的强调光照。一间黑暗的服务器机房应使用 `0x2a2a40` 的墙壁，而非 `0x0a0a0a`。一个洞穴应使用 `0x445544` 的岩石，而非 `0x111111`。用后处理（暗角、调色）来营造氛围，而不是让基础色变得不可见。

### 视觉质量（强制 — 全部满足）

**渲染管线：**
- `PCFSoftShadowMap` 配合 4096x4096 阴影贴图，`shadow.normalBias = 0.02` 以消除阴影瑕疵
- `ACESFilmicToneMapping`，`toneMappingExposure` 按场景调校（**1.0–1.4**，默认 1.2，切勿低于 1.0）
- `outputColorSpace = THREE.SRGBColorSpace`
- `setPixelRatio(Math.min(devicePixelRatio, 2))`

**后处理栈（全部使用，代码见 graphics-quality.md）：**
- RenderPass → **SSAO**（SSAOPass，用于环境光遮蔽深度）→ **Bloom**（UnrealBloomPass，微妙的 0.25–0.5 强度）→ **调色**（自定义 ShaderPass：对比度、饱和度、暗角）→ **FXAA**（最后一道）
- 根据类型选择后处理预设：Cinematic、Stylized、Dark 或 Bright Outdoors（见 graphics-quality.md）
- **暗角强度必须 <= 0.3** — 过强的暗角会让边缘太暗

**灯光装置（至少 4 盏灯）：**
- **主光（Key light）**：DirectionalLight（暖色，强度 **2.0–3.0**，投射阴影）
- **补光（Fill light）**：DirectionalLight（冷色调，对侧，**0.5–1.0** 强度，无阴影）
- **半球光（Hemisphere light）**：天空色 + 地面色，强度 **0.4–0.6**
- **环境光（Ambient light）**：强度 **0.5–0.8** — 这是防止场景过暗的安全网
- **边缘/强调光（Rim/accent light）**：突出角色边缘，增加层次感
- 可选：用于火焰/魔法的点光源，用于戏剧性聚焦的聚光灯
- 室内场景：在空间中分布**至少 4 个 PointLight**，强度 1.0+，照射范围覆盖整个房间

**天空（切勿使用纯色背景）：**
- 使用渐变**天空穹顶着色器**（见 graphics-quality.md 的 `createSkyDome`），带太阳圆盘 + 光晕辉光
- 将雾的颜色与天空穹顶的地平线颜色相匹配
- 夜晚场景：使用深蓝色（不是黑色）天空 + 星空 + 月亮，并提升环境光以做补偿

**材质 — 关键物体使用 MeshPhysicalMaterial：**
- **冰/玻璃/水**：用 `transmission`、`thickness`、`ior` 实现真实的透明效果
- **金属**：`metalness: 1.0`，低 `roughness`，`envMapIntensity > 1`
- **自发光**：熔岩、霓虹、魔法 — 使用 `emissiveIntensity: 2.0+`（这些会随 bloom 发光）
- **皮肤/有机体**：调校的 `roughness: 0.6–0.7`，暖色
- 为每种材质类型使用合适的 roughness（雪=0.8，塑料=0.3，铬=0.05）
- 切勿对可见游戏物体使用默认的 MeshBasicMaterial

**环境贴图（反射）：**
- 使用 `PMREMGenerator` 从一个天空场景生成程序化环境贴图
- 应用为 `scene.environment`，使所有 PBR 材质自动获得反射
- 这一步极大地提升每个金属/光泽表面的视觉质量

**程序纹理：**
- 使用基于 canvas 的噪声纹理来表现地面变化（见 graphics-quality.md 的 `createNoiseTexture`）
- 从噪声生成法线贴图，以在不增加几何体的情况下表现表面细节
- 在地形上使用顶点颜色实现基于高度的着色（草→岩石→雪）

**环境细节：**
- 地形：使用细分的 PlaneGeometry，配合基于噪声的高度位移和顶点颜色
- 草地：带颜色变化的实例化弯曲草叶广告牌（草地需 5000+ 草叶）
- 水面：自定义顶点着色器，带多倍频波浪动画 + 波峰泡沫
- 树木/岩石：使用带缩放/旋转变化的 InstancedMesh，每个生物群系 3+ 种类型
- 地面散布物：通过实例化放置小型细节物体（花、卵石、蘑菇）

**粒子 — 使用基于着色器的粒子（见 graphics-quality.md）：**
- 自定义顶点/片元着色器，实现尺寸衰减、淡出、颜色插值
- 火焰/魔法/火花用 additive 混合，烟雾/尘土用 normal 混合
- 用于弹道和速度效果的拖尾飘带
- 至少包含：命中粒子、环境粒子（尘土/雪/落叶）和特效粒子

### 玩法质量（强制）
- **打击感（Juice）**：屏幕震动、后坐力、视角晃动、命中闪光、粒子 — 让交互富有冲击力
- **流畅移动**：速度 + 摩擦 + 加速度，lerp/slerp 过渡
- **声音**：所有关键交互的程序化音频
- **响应式 UI**：菜单过渡、悬停状态、选择指示器

### 素材质量（强制）
- **角色**：每个角色 15-30+ 个基础几何体。使其可辨识且富有表现力。
- **生物/敌人**：各自在视觉上有区别。如果用户描述了具体的动物/生物，捕捉它们的关键特征（老虎的条纹、浣熊的面罩等）。
- **环境**：丰富的装饰、多变的尺度、每个生物群系内协调的配色。使用顶点颜色和程序纹理，而非平淡统一的颜色。

### 代码质量
- **性能**：重复物体用 InstancedMesh、对象池、尽量减少每帧分配
- **所有魔法数值放入顶部的 CONSTANTS 对象**
- **模块化的各部分**配有清晰注释 — 便于通过 Edit 工具迭代

### 游戏流程（强制）
1. **标题画面**：游戏名称、动画 3D 背景、"Click to Play"、控制说明列表
2. **游戏过程**：带 HUD 的完整游戏（可能包含多种模式：大地图、战斗、菜单）
3. **游戏结束/胜利画面**：最终分数/统计、"Click to Restart"

## 阶段 5：服务与交付

### 本地服务器
```bash
bash "${CLAUDE_SKILL_DIR}/scripts/serve.sh" /tmp/game-build
```

### 发布到网络（here.now）
在本地提供服务后，再使用 here.now 将游戏发布到一个可分享的在线 URL（24 小时匿名链接）：

```bash
bash /home/ke/.agents/skills/here-now/scripts/publish.sh /tmp/game-build
```

这会上传游戏并返回类似 `https://bright-canvas-a7k2.here.now/` 的在线 URL。链接持续 24 小时（匿名）或永久（带 `HERENOW_API_KEY`）。

如果找不到发布脚本，则回退到仅使用本地服务器。

告知用户：
1. **本地 URL**（localhost）
2. **可分享的在线 URL**（here.now）— 提及它将在 24 小时后过期
3. 完整的控制映射
4. 游戏目标和机制摘要
5. 可迭代的内容（建议可能的新增/更改）

## 阶段 6：更新进度追踪

每次生成或迭代后，更新 `/tmp/game-build/progress.md`：

```markdown
# [Game Title]

## Original Request
[First user prompt]

## Current State
[What's built and working]

## Iteration History
- [date/order]: [what was changed]

## Entity Roster
- Player: [description]
- Enemies: [list with descriptions]
- NPCs: [list]
- Creatures: [list if applicable]

## Systems Active
- [x] Movement/controls
- [x] Combat (type: realtime/turnbased)
- [ ] Inventory
- [ ] Dialogue
- etc.

## Known Issues
- [any bugs or rough edges]

## Suggested Next Steps
- [ideas for what to add next]
```

## 阶段 7：自查清单

交付前请核实：
- [ ] **可见性**：地板、墙壁、雾或背景上没有近黑色。玩家会交互的每个表面都必须清晰可见。使用中间色调的基础色，而非暗色。
- [ ] **相机**：对于第三人称游戏，WASD 相对于相机方向移动（而非世界坐标轴）。鼠标拖动环绕相机。
- [ ] 所有创建的物体都有对应的 `scene.add()` 调用
- [ ] 可见物体上有 `.castShadow = true`
- [ ] 相机/raycaster 已为该游戏类型配置好
- [ ] 音频上下文在用户交互时恢复
- [ ] 使用了 `composer.render()`（而非 `renderer.render()`）
- [ ] 事件监听器在重启时被清理
- [ ] HUD 元素正确更新
- [ ] 用户描述的所有实体确实出现在游戏中
- [ ] 游戏可玩且有明确目标
- [ ] 加载时无控制台错误

## 重要说明

- **单个 HTML 文件** — 所有代码内联，除 CDN 导入外无外部文件
- **优先使用程序化素材** — 一切都由 Three.js 基础几何体构成
- **用户提供的图像**：如果用户给出图像文件，查看它们并选择：
  - 用作视觉参考以构建更好的程序化模型（首选）
  - 嵌入为 base64 data URI 纹理（用于用户想要的特定纹理/精灵图）
- **Three.js v0.160.0** — 使用这个确切版本
- **便于迭代的代码** — 清晰的分段注释、顶部的 CONSTANTS、模块化结构，以便 Edit 工具能定位到特定部分
- **复杂度无硬性上限** — 如果用户想要一个完整的宝可梦游戏，就把它做出来。数千行的游戏没问题。

## 处理复杂请求 — 示例

### "Make the main character a raccoon and enemies are tigers on a snow mountain"
→ 将玩家素材工厂改为浣熊模型，创建老虎敌人工厂，将环境换成雪地生物群系（白色地面、戴雪帽的松树、雪粒子、蓝白色雾、冰岩）

### "Add a Pokemon-style catching system"
→ 添加生物数据库、捕捉机制（削弱 + 投掷）、生物仓库、队伍系统、带属性克制的回合制战斗。见 reference/game-systems.md。

### "I want to use this image as the character" [+ image file]
→ 查看图像，提取视觉特征（颜色、比例、显著元素），构建与这些特征匹配的程序化 Three.js 模型。注意：向用户说明该模型将是一种低多边形的诠释。

### "Add an inventory and crafting system"
→ 添加道具数据库、物品栏状态、拾取/丢弃机制、合成配方、物品栏 UI 面板。

### "Make it multiplayer"
→ 单文件模式不支持。说明此局限，并建议替代方案（同屏轮流、AI 对手、通过 localStorage 实现排行榜）。
