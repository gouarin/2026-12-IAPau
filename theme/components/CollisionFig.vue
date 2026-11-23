<script setup lang="ts">
// Un schéma par cas de l'issue n° 1 de NÉON : face, coin, sortie de la brique,
// jonction de deux briques, tunneling. Même trait au crayon que VocabFig.
// Convention : en graphite la balle arrive, en sanguine ce que la correction
// doit produire. Aucun texte dans le dessin : la légende est dans la slide.
// viewBox fixe 200 × 140.
import { useId } from 'vue'
import { arrowHead, ellipse, graphiteFilter, line, rect, rng } from '../lib/pencil'
import type { Pt, Stroke } from '../lib/pencil'

type Kind = 'face' | 'corner' | 'pushout' | 'seam' | 'tunnel'
const props = defineProps<{ kind: Kind }>()

interface Ball { c: Pt; r?: number; ghost?: boolean }
interface Arrow { a: Pt; b: Pt; out?: boolean; dashed?: boolean }
interface Scene { aria: string; bricks: [number, number, number, number][]; balls: Ball[]; arrows: Arrow[]; marks?: Pt[] }

const R = 11.5

const SCENES: Record<Kind, Scene> = {
  face: {
    aria: 'Une balle touche la face inférieure d’une brique et repart vers le bas, sans changer de sens horizontal',
    bricks: [[40, 22, 120, 36]],
    balls: [{ c: [100, 70] }],
    arrows: [{ a: [46, 130], b: [89, 82] }, { a: [111, 82], b: [154, 130], out: true }],
  },
  corner: {
    aria: 'Une balle touche le coin d’une brique et repart dans la direction d’où elle vient',
    bricks: [[80, 22, 110, 40]],
    balls: [{ c: [72, 70] }],
    arrows: [{ a: [34, 132], b: [69, 89] }, { a: [56, 73], b: [18, 113], out: true }],
  },
  pushout: {
    aria: 'Une balle qui chevauche le bord d’une brique est replacée juste en dessous',
    bricks: [[40, 22, 120, 40]],
    balls: [{ c: [100, 56], ghost: true }, { c: [100, 75] }],
    arrows: [{ a: [130, 52], b: [130, 80], out: true }],
  },
  seam: {
    aria: 'Une balle touche à la fois deux briques voisines et rebondit une seule fois',
    bricks: [[6, 22, 88, 34], [106, 22, 88, 34]],
    balls: [{ c: [100, 66], r: 12.5 }],
    arrows: [{ a: [54, 130], b: [88, 80] }, { a: [112, 80], b: [146, 130], out: true }],
  },
  tunnel: {
    aria: 'Entre deux images, une balle rapide passe d’un côté d’une brique à l’autre sans la toucher',
    bricks: [[40, 58, 120, 24]],
    balls: [{ c: [100, 118] }, { c: [100, 24], ghost: true }],
    arrows: [{ a: [100, 102], b: [100, 40], dashed: true }],
    marks: [[100, 86]],
  },
}

const scene = SCENES[props.kind]
const fid = `c${useId().replace(/[^a-zA-Z0-9]/g, '')}`
const seed = (k: string, i: number) => rng(`collision-${props.kind}-${k}-${i}`)

const brick = (b: [number, number, number, number], i: number): Stroke[] => rect(b[0], b[1], b[2], b[3], seed('brick', i))
const ball = (b: Ball, i: number): Stroke[] => ellipse(b.c[0], b.c[1], b.r ?? R, b.r ?? R, seed('ball', i), { passes: b.ghost ? 1 : 2 })
const mark = (p: Pt, i: number): Stroke[] => ellipse(p[0], p[1], 5, 5, seed('mark', i))
function arrow(m: Arrow, i: number): Stroke[] {
  const rand = seed('arrow', i)
  return [...line(m.a, m.b, rand, { over: 0, bow: 0.8 }), ...arrowHead(m.a, m.b, 8, rand)]
}
</script>

<template>
  <svg class="cf" viewBox="0 0 200 140" preserveAspectRatio="xMidYMid meet" role="img" :aria-label="scene.aria">
    <defs v-html="graphiteFilter(fid, 11)" />

    <rect v-for="(b, i) in scene.bricks" :key="'f' + i" :x="b[0]" :y="b[1]" :width="b[2]" :height="b[3]" class="cf-brick" />
    <template v-for="(b, i) in scene.balls" :key="'bf' + i">
      <circle v-if="!b.ghost" :cx="b.c[0]" :cy="b.c[1]" :r="b.r ?? R" class="cf-ball" />
    </template>

    <g fill="none" stroke-linecap="round" stroke-linejoin="round" :filter="`url(#${fid})`">
      <g v-for="(b, i) in scene.bricks" :key="'b' + i">
        <path v-for="(s, k) in brick(b, i)" :key="k" :d="s.d" class="cf-stroke" :stroke-width="1.5 * s.w" :stroke-opacity="s.o" />
      </g>
      <g v-for="(b, i) in scene.balls" :key="'o' + i" :stroke-dasharray="b.ghost ? '3.5 3.5' : undefined">
        <path v-for="(s, k) in ball(b, i)" :key="k" :d="s.d" class="cf-stroke is-blue" :stroke-width="1.5 * s.w" :stroke-opacity="s.o" />
      </g>
      <g v-for="(m, i) in scene.arrows" :key="'a' + i" :stroke-dasharray="m.dashed ? '4 4' : undefined">
        <path v-for="(s, k) in arrow(m, i)" :key="k" :d="s.d" class="cf-stroke" :class="{ 'is-accent': m.out }"
              :stroke-width="1.8 * s.w" :stroke-opacity="s.o" />
      </g>
      <g v-for="(p, i) in scene.marks ?? []" :key="'m' + i">
        <path v-for="(s, k) in mark(p, i)" :key="k" :d="s.d" class="cf-stroke is-accent" :stroke-width="1.8 * s.w" :stroke-opacity="s.o" />
      </g>
    </g>
  </svg>
</template>

<style>
.cf { width: 100%; height: auto; display: block; overflow: visible; }
.cf .cf-brick { fill: var(--surface-2); stroke: none; }
.cf .cf-ball { fill: var(--blue-soft); stroke: none; }
.cf .cf-stroke { stroke: var(--graphite); }
.cf .cf-stroke.is-accent { stroke: var(--accent); }
.cf .cf-stroke.is-blue { stroke: var(--blue); }
</style>
