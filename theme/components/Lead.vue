<script setup lang="ts">
/** Phrase d'ouverture. `size="lg"` pour une définition lue de loin. */
defineProps<{ size?: 'md' | 'lg' }>()
</script>

<template>
  <div class="lead" :class="{ 'is-lg': size === 'lg' }"><slot /></div>
</template>
