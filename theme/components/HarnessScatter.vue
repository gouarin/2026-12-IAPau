<script setup lang="ts">
// FrontierHarness Eval v1.1 : taux de réussite et coût par tâche réussie pour
// 22 configurations de harnais, cinq modèles confondus (1 240 essais notés par
// configuration). Valeurs du tableau « Full results » du dépôt
// frontier-harness-eval/eval, relevées le 23 novembre 2026.
// Filets nets (c'est une mesure établie), Pi en sanguine. Seuls les harnais
// cités ailleurs dans le deck et les extrêmes sont nommés.

interface P { name: string; cost: number; rate: number; label?: boolean; dx?: number; dy?: number; anchor?: 'start' | 'end' | 'middle'; hi?: boolean }

const POINTS: P[] = [
  { name: 'Codex CLI', cost: 0.937, rate: 61.1, label: true, dy: 9 },
  { name: 'Pi', cost: 0.976, rate: 57.7, label: true, anchor: 'end', dx: -13, hi: true },
  { name: 'OpenCode v2', cost: 0.978, rate: 57.3, label: true, dx: -6, dy: 22 },
  { name: 'Oh My Pi', cost: 0.983, rate: 57.3 },
  { name: 'ZCode', cost: 1.06, rate: 61.9, label: true, dy: 1 },
  { name: 'KimiCode', cost: 1.09, rate: 60.2 },
  { name: 'OpenCode v1', cost: 1.12, rate: 57.4 },
  { name: 'Maka', cost: 1.13, rate: 57.7 },
  { name: 'MiniMax Code', cost: 1.14, rate: 56.8 },
  { name: 'DSH Minimal', cost: 1.15, rate: 57.4 },
  { name: 'Hermes Agent', cost: 1.16, rate: 59.9 },
  { name: 'Cline CLI', cost: 1.19, rate: 57.7, label: true },
  { name: 'Grok Build', cost: 1.2, rate: 60.0 },
  { name: 'Alma', cost: 1.22, rate: 59.7 },
  { name: 'DSH Creator', cost: 1.27, rate: 56.1 },
  { name: 'DSH Standard', cost: 1.27, rate: 55.0, label: true, anchor: 'end', dx: -11 },
  { name: 'mini-SWE-agent', cost: 1.29, rate: 58.6 },
  { name: 'DSH Code', cost: 1.32, rate: 55.2 },
  { name: 'Exo', cost: 1.36, rate: 50.6, label: true },
  { name: 'GitHub Copilot CLI', cost: 1.38, rate: 56.9, label: true },
  { name: 'Claude Code', cost: 1.55, rate: 58.9, label: true, anchor: 'end', dx: -11 },
  { name: 'Antigravity CLI', cost: 1.63, rate: 55.0, label: true, anchor: 'end', dx: -11 },
]

const W = 600
const H = 400
const L = 62
const R = 590
const T = 22
const B = 330
const X0 = 0.86
const X1 = 1.7
const Y0 = 49.4
const Y1 = 63

const x = (c: number) => L + ((c - X0) / (X1 - X0)) * (R - L)
const y = (r: number) => B - ((r - Y0) / (Y1 - Y0)) * (B - T)
const fr = (n: number) => n.toFixed(2).replace('.', ',')

const XT = [1, 1.2, 1.4, 1.6]
const YT = [50, 52, 54, 56, 58, 60, 62]
</script>

<template>
  <svg class="hs" :viewBox="`0 0 ${W} ${H}`" preserveAspectRatio="xMidYMid meet" role="img"
       aria-label="Nuage de points : taux de réussite en fonction du coût par tâche réussie, pour 22 configurations de harnais, cinq modèles confondus. ZCode 61,9 %, Codex CLI 61,1 %, Claude Code 58,9 %, Pi 57,7 %, Cline CLI 57,7 %, OpenCode v2 57,3 %, GitHub Copilot CLI 56,9 %, DSH Standard 55,0 %, Antigravity CLI 55,0 %, Exo 50,6 %.">
    <g class="hs-grid">
      <line v-for="t in YT" :key="'y' + t" :x1="L" :x2="R" :y1="y(t)" :y2="y(t)" />
      <line v-for="t in XT" :key="'x' + t" :x1="x(t)" :x2="x(t)" :y1="T" :y2="B" />
    </g>
    <line class="hs-axis" :x1="L" :x2="R" :y1="B" :y2="B" />
    <line class="hs-axis" :x1="L" :x2="L" :y1="T" :y2="B" />

    <text v-for="t in YT" :key="'yl' + t" :x="L - 10" :y="y(t) + 5" text-anchor="end" class="hs-tick">{{ t }} %</text>
    <text v-for="t in XT" :key="'xl' + t" :x="x(t)" :y="B + 22" text-anchor="middle" class="hs-tick">{{ fr(t) }} $</text>
    <text :x="(L + R) / 2" :y="H - 14" text-anchor="middle" class="hs-title">coût par tâche réussie</text>
    <text :x="14" :y="(T + B) / 2" text-anchor="middle" class="hs-title" :transform="`rotate(-90 14 ${(T + B) / 2})`">taux de réussite</text>

    <circle v-for="p in POINTS.filter(q => !q.label)" :key="p.name" :cx="x(p.cost)" :cy="y(p.rate)" r="4.5" class="hs-dot is-quiet" />
    <g v-for="p in POINTS.filter(q => q.label)" :key="p.name">
      <circle :cx="x(p.cost)" :cy="y(p.rate)" :r="p.hi ? 7.5 : 5.5" class="hs-dot" :class="{ 'is-hi': p.hi }" />
      <text :x="x(p.cost) + (p.dx ?? 11)" :y="y(p.rate) + (p.dy ?? 5)" :text-anchor="p.anchor ?? 'start'"
            class="hs-label" :class="{ 'is-hi': p.hi }">{{ p.name }}</text>
    </g>
  </svg>
</template>

<style>
.hs { width: 100%; height: 100%; display: block; }
.hs .hs-grid line { stroke: var(--line); stroke-width: 1; }
.hs .hs-axis { stroke: var(--line-2); stroke-width: 1; }
.hs .hs-tick { font-family: var(--font-mono); font-size: 13px; fill: var(--muted); }
.hs .hs-title { font-family: var(--font-text); font-size: 13.5px; fill: var(--muted); }
.hs .hs-dot { stroke: var(--paper); stroke-width: 1.5; }
.hs .hs-dot { fill: var(--graphite); }
.hs .hs-dot.is-quiet { fill: var(--line-2); }
.hs .hs-dot.is-hi { fill: var(--accent); }
.hs .hs-label { font-family: var(--font-text); font-size: 14.5px; font-weight: 520; fill: var(--ink-soft); }
.hs .hs-label.is-hi { fill: var(--accent-deep); font-weight: 700; font-size: 16.5px; }
</style>
