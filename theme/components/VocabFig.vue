<script setup lang="ts">
// Un schéma par terme du vocabulaire : llm, rag, mcp, skill, subagent.
// Même vocabulaire graphique que ToolLoop : cadres au crayon, flèches
// numérotées, bleu en appui, sanguine pour ce qu'il faut suivre.
// viewBox fixe 900 × 250 : la géométrie reste exacte à toutes les tailles.
import { useId } from 'vue'
import { arrowHead, graphiteFilter, line, rect, rng } from '../lib/pencil'
import type { Pt, Stroke } from '../lib/pencil'

type Tone = 'plain' | 'accent' | 'blue' | 'quiet'
type Term = 'llm' | 'rag' | 'mcp' | 'skill' | 'subagent'

interface Box {
  x: number; y: number; w: number; h: number
  tone?: Tone
  /** titre, en police de titre */
  label?: string
  /** précision, en mono capitales */
  role?: string
  /** titre et précision en haut à gauche plutôt qu'au centre */
  top?: boolean
  /** aplat léger derrière le cadre */
  fill?: boolean
  /** petit libellé de ligne, au centre */
  text?: string
  mono?: boolean
  dashed?: boolean
  light?: boolean
}
interface Arrow {
  a: Pt; b: Pt
  tone?: Tone
  n?: string
  label?: string
  /** position du libellé ; par défaut au-dessus du milieu */
  at?: Pt
  anchor?: 'start' | 'middle' | 'end'
  head?: boolean
}
interface Txt { x: number; y: number; t: string; cls: string; anchor?: 'start' | 'middle' | 'end'; tone?: Tone }
interface Rule { a: Pt; b: Pt; tone?: Tone }
interface Scene { aria: string; boxes: Box[]; arrows: Arrow[]; texts: Txt[]; rules: Rule[] }

const props = defineProps<{ term: Term }>()

// ── LLM : deux grilles de 32 blocs, toutes actives ou presque aucune ──────
function grid(x0: number, y0: number, active: (c: number, r: number) => boolean): Box[] {
  const out: Box[] = []
  for (let r = 0; r < 4; r++) {
    for (let c = 0; c < 8; c++) {
      const on = active(c, r)
      out.push({ x: x0 + c * 36, y: y0 + r * 26, w: 30, h: 20, tone: on ? 'blue' : 'quiet', fill: on, light: !on })
    }
  }
  return out
}
function panel(x0: number, title: string, models: string, l1: string, l2: string, active: (c: number, r: number) => boolean): Scene {
  return {
    aria: '',
    boxes: grid(x0 + 66, 66, active),
    arrows: [
      { a: [x0, 115], b: [x0 + 54, 115], label: 'texte', at: [x0 + 27, 104] },
      { a: [x0 + 360, 115], b: [x0 + 414, 115], label: 'token', at: [x0 + 387, 104] },
    ],
    texts: [
      { x: x0 + 66, y: 26, t: title, cls: 'vf-title' },
      { x: x0 + 66, y: 46, t: models, cls: 'vf-role' },
      { x: x0 + 66, y: 204, t: l1, cls: 'vf-strong' },
      { x: x0 + 66, y: 224, t: l2, cls: 'vf-note' },
    ],
    rules: [],
  }
}
function llm(): Scene {
  const a = panel(0, 'dense', 'Gemma 4 31B · Qwen3.8 27B', '31 Mds de paramètres, tous utilisés', 'à chaque token', () => true)
  const b = panel(480, 'mélange d’experts (MoE)', 'DeepSeek V4.1 Flash', '552 Mds de paramètres, 8 à 16 Mds utilisés', 'à chaque token : quelques experts, choisis par un routeur',
    (c, r) => (c === 2 && r === 1) || (c === 5 && r === 2))
  return {
    aria: 'Un modèle dense utilise tous ses paramètres à chaque token, un mélange d’experts quelques-uns seulement',
    boxes: [...a.boxes, ...b.boxes],
    arrows: [...a.arrows, ...b.arrows],
    texts: [...a.texts, ...b.texts],
    rules: [],
  }
}

// ── RAG : la recherche se fait hors du modèle, avant l'appel ──────────────
function rag(): Scene {
  return {
    aria: 'Une question déclenche une recherche dans un index ; les extraits trouvés sont ajoutés au prompt envoyé au modèle',
    boxes: [
      { x: 206, y: 14, w: 150, h: 56, tone: 'blue', light: true },
      { x: 198, y: 22, w: 150, h: 56, tone: 'blue', label: 'index', role: 'vos documents', fill: true },
      { x: 0, y: 144, w: 130, h: 56, label: 'question', role: 'utilisateur' },
      { x: 198, y: 144, w: 150, h: 56, tone: 'blue', label: 'recherche', role: 'programme' },
      { x: 416, y: 112, w: 196, h: 120, tone: 'accent', label: 'prompt', top: true },
      { x: 432, y: 150, w: 164, h: 22, text: 'question', tone: 'quiet' },
      { x: 432, y: 178, w: 164, h: 22, text: 'extrait', tone: 'blue', fill: true },
      { x: 432, y: 204, w: 164, h: 22, text: 'extrait', tone: 'blue', fill: true },
      { x: 680, y: 144, w: 110, h: 56, label: 'modèle', role: 'LLM' },
    ],
    arrows: [
      { a: [138, 172], b: [190, 172], n: '1' },
      { a: [273, 86], b: [273, 136], tone: 'blue', n: '2', label: 'les extraits les plus proches', at: [260, 115], anchor: 'end' },
      { a: [356, 172], b: [408, 172], tone: 'blue', n: '3' },
      { a: [620, 172], b: [672, 172], tone: 'accent', n: '4' },
      { a: [798, 172], b: [850, 172], label: 'réponse', at: [850, 160], anchor: 'middle' },
    ],
    texts: [],
    rules: [],
  }
}

// ── MCP : un même protocole entre le harnais et chaque serveur ────────────
function mcp(): Scene {
  const servers = [['forge', 12], ['base de données', 97], ['navigateur', 182]] as const
  return {
    aria: 'Le harnais, client MCP, relie le modèle à plusieurs serveurs MCP qui exposent chacun des tools',
    boxes: [
      { x: 0, y: 97, w: 120, h: 56, label: 'modèle', role: 'LLM' },
      { x: 300, y: 82, w: 190, h: 86, tone: 'accent', label: 'harnais', role: 'client MCP' },
      ...servers.map(([role, y]) => ({ x: 680, y, w: 220, h: 56, tone: 'blue' as Tone, label: 'serveur MCP', role, fill: true })),
    ],
    arrows: [
      { a: [292, 112], b: [128, 112], label: 'description des tools', at: [210, 101] },
      { a: [128, 140], b: [292, 140], tone: 'accent', label: 'appel d’un tool', at: [210, 159] },
      { a: [498, 108], b: [672, 44], tone: 'accent' },
      { a: [498, 125], b: [672, 125], tone: 'accent', label: 'MCP', at: [585, 114] },
      { a: [498, 142], b: [672, 206], tone: 'accent' },
    ],
    texts: [],
    rules: [],
  }
}

// ── Skill : la description est toujours là, le corps arrive à la demande ──
function skill(): Scene {
  return {
    aria: 'Le nom et la description du skill sont dans le contexte à chaque requête ; le corps de SKILL.md y entre seulement quand l’agent le lit',
    boxes: [
      { x: 0, y: 8, w: 310, h: 234, label: 'dossier du skill', role: 'sur le disque', top: true },
      { x: 18, y: 64, w: 274, h: 116, tone: 'quiet' },
      { x: 30, y: 96, w: 250, h: 30, tone: 'accent', text: 'nom, description', fill: true },
      { x: 30, y: 136, w: 250, h: 30, tone: 'blue', text: 'corps : la procédure', fill: true },
      { x: 18, y: 196, w: 130, h: 30, tone: 'quiet', text: 'scripts/', mono: true },
      { x: 162, y: 196, w: 130, h: 30, tone: 'quiet', text: 'references/', mono: true },
      { x: 590, y: 8, w: 310, h: 234, label: 'contexte du modèle', role: 'ce qu’il lit', top: true },
      { x: 608, y: 64, w: 274, h: 30, tone: 'quiet', text: 'prompt système' },
      { x: 608, y: 104, w: 274, h: 30, tone: 'accent', text: 'nom, description', fill: true },
      { x: 608, y: 144, w: 274, h: 30, tone: 'quiet', text: 'votre demande' },
      { x: 608, y: 196, w: 274, h: 30, tone: 'blue', text: 'corps : la procédure', fill: true, dashed: true },
    ],
    arrows: [
      { a: [290, 111], b: [600, 119], tone: 'accent', n: '1', label: 'à chaque requête', at: [445, 100] },
      { a: [290, 151], b: [600, 211], tone: 'blue', n: '2', label: 'à la demande, avec read', at: [432, 228] },
    ],
    texts: [{ x: 30, y: 84, t: 'SKILL.md', cls: 'vf-mono' }],
    rules: [],
  }
}

// ── Sous-agent : deux contextes, seule la conclusion revient ──────────────
function subagent(): Scene {
  const r = rng('vocab-sub-lines')
  const lines = (x: number, y0: number, n: number, max: number, tone: Tone): Rule[] =>
    Array.from({ length: n }, (_, i) => ({ a: [x, y0 + i * 18] as Pt, b: [x + max * (0.55 + r() * 0.45), y0 + i * 18] as Pt, tone }))
  return {
    aria: 'L’agent principal envoie une tâche à un sous-agent, qui travaille dans son propre contexte et ne renvoie que sa conclusion',
    boxes: [
      { x: 0, y: 8, w: 330, h: 234, label: 'agent principal', role: 'son contexte : toute la session', top: true },
      { x: 570, y: 8, w: 330, h: 234, tone: 'blue', label: 'sous-agent', role: 'son contexte : la tâche seule', top: true },
    ],
    arrows: [
      { a: [338, 82], b: [562, 82], n: '1', label: 'une tâche', at: [450, 71] },
      { a: [562, 212], b: [338, 212], tone: 'accent', n: '3', label: 'sa conclusion', at: [450, 201] },
    ],
    texts: [
      { x: 450, y: 126, t: '2', cls: 'vf-num', anchor: 'middle', tone: 'blue' },
      { x: 450, y: 144, t: 'il lit, cherche,', cls: 'vf-note', anchor: 'middle' },
      { x: 450, y: 160, t: 'essaie, seul', cls: 'vf-note', anchor: 'middle' },
    ],
    rules: [
      ...lines(20, 74, 7, 250, 'plain'),
      { a: [20, 212], b: [200, 212], tone: 'accent' },
      { a: [590, 82], b: [760, 82], tone: 'plain' },
      ...lines(590, 110, 5, 250, 'blue'),
      { a: [590, 212], b: [770, 212], tone: 'accent' },
    ],
  }
}

const scene = { llm, rag, mcp, skill, subagent }[props.term]()

const fid = `v${useId().replace(/[^a-zA-Z0-9]/g, '')}`
const frame = (b: Box, i: number): Stroke[] =>
  rect(b.x, b.y, b.w, b.h, rng(`vocab-${props.term}-box-${i}`), { over: b.h < 40 ? 1.5 : 3, bow: 0.8, wobble: 0.35 })
function arrow(m: Arrow, i: number): Stroke[] {
  const r = rng(`vocab-${props.term}-arrow-${i}`)
  return [
    ...line(m.a, m.b, r, { wobble: 0.35, bow: 0.8, over: 0, passes: 2 }),
    ...(m.head === false ? [] : arrowHead(m.a, m.b, 10, r)),
  ]
}
const rule = (l: Rule, i: number): Stroke[] =>
  line(l.a, l.b, rng(`vocab-${props.term}-rule-${i}`), { wobble: 0.3, bow: 0.5, over: 0, passes: 1 })
const mid = (m: Arrow): Pt => m.at ?? [(m.a[0] + m.b[0]) / 2, Math.min(m.a[1], m.b[1]) - 9]
</script>

<template>
  <svg class="vf" viewBox="0 0 900 250" preserveAspectRatio="xMidYMid meet" role="img" :aria-label="scene.aria">
    <defs v-html="graphiteFilter(fid, 9)" />

    <template v-for="(b, i) in scene.boxes" :key="'f' + i">
      <rect v-if="b.fill" :x="b.x" :y="b.y" :width="b.w" :height="b.h" class="vf-fill" :class="`is-${b.tone ?? 'plain'}`" />
    </template>

    <g fill="none" stroke-linecap="round" :filter="`url(#${fid})`">
      <g v-for="(b, i) in scene.boxes" :key="'b' + i" :stroke-dasharray="b.dashed ? '5 5' : undefined">
        <path v-for="(s, k) in frame(b, i)" :key="k" :d="s.d" class="vf-stroke"
              :class="[`is-${b.tone ?? 'plain'}`, { 'is-light': b.light }]"
              :stroke-width="(b.h < 40 ? 1.1 : 1.35) * s.w" :stroke-opacity="s.o" />
      </g>
      <g v-for="(l, i) in scene.rules" :key="'r' + i">
        <path v-for="(s, k) in rule(l, i)" :key="k" :d="s.d" class="vf-stroke" :class="`is-${l.tone ?? 'plain'}`"
              stroke-width="2.4" :stroke-opacity="0.5 * s.o" />
      </g>
      <g v-for="(m, i) in scene.arrows" :key="'a' + i" stroke-linejoin="round">
        <path v-for="(s, k) in arrow(m, i)" :key="k" :d="s.d" class="vf-stroke" :class="`is-${m.tone ?? 'plain'}`"
              :stroke-width="1.55 * s.w" :stroke-opacity="s.o" />
      </g>
    </g>

    <template v-for="(b, i) in scene.boxes" :key="'t' + i">
      <template v-if="b.label">
        <text :x="b.top ? b.x + 18 : b.x + b.w / 2" :y="b.top ? b.y + 27 : b.y + b.h / 2 + (b.role ? -2 : 6)"
              :text-anchor="b.top ? 'start' : 'middle'" class="vf-title" :class="`is-${b.tone ?? 'plain'}`">{{ b.label }}</text>
        <text v-if="b.role" :x="b.top ? b.x + 18 : b.x + b.w / 2" :y="b.top ? b.y + 44 : b.y + b.h / 2 + 15"
              :text-anchor="b.top ? 'start' : 'middle'" class="vf-role">{{ b.role }}</text>
      </template>
      <text v-if="b.text" :x="b.x + b.w / 2" :y="b.y + b.h / 2 + 4.5" text-anchor="middle"
            :class="[b.mono ? 'vf-mono' : 'vf-row', `is-${b.tone ?? 'plain'}`]">{{ b.text }}</text>
    </template>

    <template v-for="(m, i) in scene.arrows" :key="'l' + i">
      <text v-if="m.n || m.label" :x="mid(m)[0]" :y="mid(m)[1]" :text-anchor="m.anchor ?? 'middle'" class="vf-label">
        <tspan v-if="m.n" class="vf-num" :class="`is-${m.tone ?? 'plain'}`">{{ m.n }}</tspan><tspan v-if="m.label" :dx="m.n ? 6 : 0">{{ m.label }}</tspan>
      </text>
    </template>

    <text v-for="(t, i) in scene.texts" :key="'x' + i" :x="t.x" :y="t.y" :text-anchor="t.anchor ?? 'start'"
          :class="[t.cls, t.tone ? `is-${t.tone}` : '']">{{ t.t }}</text>
  </svg>
</template>

<style>
.vf { width: 100%; height: 100%; display: block; overflow: visible; }

.vf .vf-stroke { stroke: var(--graphite); }
.vf .vf-stroke.is-accent { stroke: var(--accent); }
.vf .vf-stroke.is-blue { stroke: var(--blue); }
.vf .vf-stroke.is-quiet { stroke: var(--graphite-2); }
.vf .vf-stroke.is-light { opacity: 0.55; }

.vf .vf-fill { stroke: none; }
.vf .vf-fill.is-plain { fill: var(--surface); }
.vf .vf-fill.is-accent { fill: var(--accent-soft); }
.vf .vf-fill.is-blue { fill: var(--blue-soft); }

.vf text { fill: var(--ink); }
.vf .vf-title {
  font-family: var(--font-title);
  font-size: 16px;
  font-weight: 650;
  letter-spacing: -0.01em;
}
.vf .vf-title.is-accent { fill: var(--accent-deep); }
.vf .vf-title.is-blue { fill: var(--blue-deep); }
.vf .vf-role {
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  fill: var(--muted);
}
.vf .vf-row { font-family: var(--font-text); font-size: 12.5px; font-weight: 500; fill: var(--ink-soft); }
.vf .vf-row.is-accent { fill: var(--accent-deep); }
.vf .vf-row.is-blue { fill: var(--blue-deep); }
.vf .vf-mono { font-family: var(--font-mono); font-size: 11.5px; fill: var(--ink-soft); }
.vf .vf-label { font-family: var(--font-text); font-size: 13px; font-weight: 620; }
.vf .vf-num { font-family: var(--font-mono); font-size: 13px; font-weight: 600; fill: var(--ink-soft); }
.vf .vf-num.is-accent { fill: var(--accent-deep); }
.vf .vf-num.is-blue { fill: var(--blue-deep); }
.vf .vf-strong { font-family: var(--font-text); font-size: 13.5px; font-weight: 620; }
.vf .vf-note { font-family: var(--font-text); font-size: 12px; fill: var(--muted); }
</style>
