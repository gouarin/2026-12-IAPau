<script setup lang="ts">
// Artificial Analysis Intelligence Index v5.0.2 (9 évaluations). Valeurs de la
// page artificialanalysis.ai/leaderboards/models, relevées le 2 décembre 2026.
// Une barre par modèle, avec son meilleur réglage d'effort. Les 14 premiers du
// classement, puis les trois modèles de l'atelier. Gris : propriétaire ;
// bleu : poids ouverts (Kimi K3.1 Pro : licence à usage commercial restreint).

interface B { name: string; score: number; open?: boolean }

const TOP: B[] = [
  { name: 'Claude Fable 5.2 (max)', score: 64.77 },
  { name: 'GPT-6.2 Astra (max)', score: 62.19 },
  { name: 'Gemini 4 Neon (xhigh)', score: 61.55 },
  { name: 'Gemini 4 Carbon (high)', score: 60.13 },
  { name: 'Claude Opus 5.5 (max)', score: 59.12 },
  { name: 'GPT-6.2 Sol (max)', score: 57.26 },
  { name: 'Claude Sonnet 5.5 (max)', score: 54.73 },
  { name: 'Gemini 4 Hydrogen (xhigh)', score: 54.07 },
  { name: 'GPT-6.1 Terra (max)', score: 51.39 },
  { name: 'Gemini 4 Argon (high)', score: 50.51 },
  { name: 'Muse Wonder Full (max)', score: 49.93 },
  { name: 'Kimi K3.1 Pro', score: 46.55, open: true },
  { name: 'Muse Wonder (max)', score: 43.73 },
  { name: 'Qwen4 Max', score: 42.79 },
]

const OURS: B[] = [
  { name: 'DeepSeek V4.1 Flash (max)', score: 32.40, open: true },
  { name: 'Qwen3.8 27B (xhigh)', score: 20.11, open: true },
  { name: 'Gemma 4 31B', score: 4.38, open: true },
]

const W = 640
const LX = 196     // fin de la colonne des noms
const X0 = 204     // ligne de base des barres
const X1 = 596     // valeur 70
const VMAX = 70
const T = 44       // haut de la première barre
const ROW = 22
const BAR = 15
const GAP = 34     // séparation avant les modèles de l'atelier

const x = (v: number) => X0 + (v / VMAX) * (X1 - X0)
const yTop = (i: number) => T + i * ROW
const yOurs = (i: number) => T + TOP.length * ROW + GAP + i * ROW
const H = yOurs(OURS.length) + 4
const BOTTOM = yOurs(OURS.length - 1) + BAR + 3

// barre ancrée à gauche, extrémité droite arrondie (4 px)
const bar = (y: number, v: number) => {
  const r = 4
  const w = Math.max(x(v) - X0, r)
  return `M${X0},${y} h${w - r} a${r},${r} 0 0 1 ${r},${r} v${BAR - 2 * r} a${r},${r} 0 0 1 ${-r},${r} h${-(w - r)} z`
}
const fmt = (v: number) => Math.round(v).toString()
const TICKS = [0, 20, 40, 60]
</script>

<template>
  <div class="ib-wrap">
  <svg class="ib" :viewBox="`0 0 ${W} ${H}`" preserveAspectRatio="xMidYMid meet" role="img"
       aria-label="Barres horizontales : Artificial Analysis Intelligence Index v5, décembre 2026. Claude Fable 5.2 65, GPT-6.2 Astra 62, Gemini 4 Neon 62, Gemini 4 Carbon 60, Claude Opus 5.5 59, GPT-6.2 Sol 57, Claude Sonnet 5.5 55, Gemini 4 Hydrogen 54, GPT-6.1 Terra 51, Gemini 4 Argon 51, Muse Wonder Full 50, Kimi K3.1 Pro (poids ouverts) 47, Muse Wonder 44, Qwen4 Max 43. Modèles de l'atelier, poids ouverts : DeepSeek V4.1 Flash 32, Qwen3.8 27B 20, Gemma 4 31B 4.">
    <!-- légende -->
    <g class="ib-legend">
      <rect :x="X0" y="6" width="12" height="12" rx="3" class="ib-bar is-prop" />
      <text :x="X0 + 18" y="16.5">propriétaire</text>
      <rect :x="X0 + 118" y="6" width="12" height="12" rx="3" class="ib-bar is-open" />
      <text :x="X0 + 136" y="16.5">poids ouverts</text>
    </g>

    <!-- grille -->
    <g class="ib-grid">
      <line v-for="t in TICKS" :key="t" :x1="x(t)" :x2="x(t)" :y1="T - 8" :y2="BOTTOM" />
    </g>

    <g v-for="(b, i) in TOP" :key="b.name">
      <text :x="LX" :y="yTop(i) + 12" text-anchor="end" class="ib-name" :class="{ 'is-open': b.open }">{{ b.name }}</text>
      <path :d="bar(yTop(i), b.score)" class="ib-bar" :class="b.open ? 'is-open' : 'is-prop'" />
      <text :x="x(b.score) + 6" :y="yTop(i) + 12" class="ib-val" :class="{ 'is-open': b.open }">{{ fmt(b.score) }}</text>
    </g>

    <!-- modèles de l'atelier -->
    <line class="ib-sep" x1="8" :x2="X1" :y1="yOurs(0) - 19" :y2="yOurs(0) - 19" />
    <text :x="LX" :y="yOurs(0) - 6" text-anchor="end" class="ib-group">modèles de l’atelier</text>
    <g v-for="(b, i) in OURS" :key="b.name">
      <text :x="LX" :y="yOurs(i) + 12" text-anchor="end" class="ib-name is-open">{{ b.name }}</text>
      <path :d="bar(yOurs(i), b.score)" class="ib-bar is-open" />
      <text :x="x(b.score) + 6" :y="yOurs(i) + 12" class="ib-val is-open">{{ fmt(b.score) }}</text>
    </g>
  </svg>
  </div>
</template>

<style>
/* Le SVG sort du flux : sa hauteur suit la cellule (et non son rapport
   largeur/hauteur), il ne peut donc pas pousser la grille hors du slide. */
.ib-wrap { position: relative; width: 100%; height: 100%; min-height: 0; }
.ib { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.ib .ib-grid line { stroke: var(--line); stroke-width: 1; }
.ib .ib-sep { stroke: var(--line-2); stroke-width: 1; stroke-dasharray: 3 4; }
.ib .ib-bar.is-prop { fill: #8e8f94; }
.ib .ib-bar.is-open { fill: var(--blue); }
.ib .ib-legend text { font-family: var(--font-text); font-size: 12.5px; fill: var(--muted); }
.ib .ib-name { font-family: var(--font-text); font-size: 12.5px; fill: var(--ink-soft); }
.ib .ib-name.is-open { fill: var(--ink); font-weight: 640; }
.ib .ib-val { font-family: var(--font-mono); font-size: 12px; fill: var(--muted); }
.ib .ib-val.is-open { fill: var(--ink); font-weight: 700; }
.ib .ib-group { font-family: var(--font-mono); font-size: 11px; letter-spacing: 0.03em; fill: var(--muted); }

html.dark .ib .ib-bar.is-prop { fill: #7d7e84; }
</style>
