<script lang="ts">
import { ref } from 'vue'

// Keep the selected student when Slidev unmounts and later restores the slide.
const savedSelection = ref(1)
</script>

<script setup lang="ts">
import { computed } from 'vue'
import { useNav } from '@slidev/client'

defineProps<{ active: boolean }>()
const { isPrintMode } = useNav()
const selected = savedSelection
function choose(index: number) {
  selected.value = index
}
const teacher = [-1, 1]
const data = [0.5, 0.5]
function kl(p: number[], q: number[]) {
  const value = p.reduce((sum, mass, i) => mass ? sum + mass * Math.log(mass / q[i]) : sum, 0)
  if (value === Infinity) return '∞'
  return value === 0 ? '0' : value.toFixed(3)
}
const students = [
  { label: 'Same signs', outputs: teacher },
  { label: 'Flipped signs', outputs: [1, -1] },
  { label: 'Always +1', outputs: [1, 1] },
].map(({ label, outputs }) => {
  // The two signs of standard Gaussian noise have equal probability.
  const prob = teacher.map(x => outputs.filter(y => x === y).length / 2)
  const mse = outputs.reduce((sum, x, i) => sum + (x - teacher[i]) ** 2 / 2, 0)
  return { label, outputs, prob, mse, forward: kl(data, prob), reverse: kl(prob, data) }
})
const student = computed(() => students[selected.value])
const sign = (x: number) => x < 0 ? '−1' : '+1'
const pose = (x: number) => x < 0 ? 'Left (−1)' : 'Right (+1)'
const row = (x: number) => x < 0 ? 57 : 122
function destination(i: number) {
  const [a, b] = student.value.outputs
  return row(student.value.outputs[i]) + (a === b ? (i ? 7 : -7) : 0)
}
</script>

<template>
  <DemoPanel data-demo="dmd-pairing" :inert="!active && !isPrintMode">
    <table v-if="isPrintMode">
      <thead><tr><th>Student</th><th>z &lt; 0</th><th>z &gt; 0</th><th>P(+1)</th><th>Paired MSE</th><th>Forward KL</th><th>Reverse KL</th></tr></thead>
      <tbody>
        <tr v-for="s in students" :key="s.label">
          <td>{{ s.label }}</td><td>{{ sign(s.outputs[0]) }}</td><td>{{ sign(s.outputs[1]) }}</td>
          <td>{{ 100 * s.prob[1] }}%</td><td>{{ s.mse }}</td><td>{{ s.forward }}</td><td>{{ s.reverse }}</td>
        </tr>
      </tbody>
    </table>
    <template v-else>
      <div class="demo-controls" role="group" aria-label="Student mapping">
        <strong>Student</strong>
        <button v-for="(s,i) in students" :key="s.label" type="button" :aria-pressed="selected === i" @click="choose(i)">{{ s.label }}</button>
      </div>
      <div class="comparison">
        <svg viewBox="0 0 760 166" role="img" :aria-label="'Teacher outputs −1 and +1 for negative and positive noise. Student outputs ' + student.outputs.map(sign).join(' and ') + ', respectively.'">
          <g class="headings">
            <text x="85" y="23">Teacher</text><text x="380" y="23">Input noise</text><text x="675" y="23">Student</text>
          </g>
          <g v-for="(x,i) in teacher" :key="x">
            <g fill="none" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" :stroke="i ? '#e17838' : 'var(--teal)'">
              <path :d="'M326 ' + row(x) + ' H157 m10 -7 l-10 7 10 7'" />
              <path :d="'M434 ' + row(x) + ' C500 ' + row(x) + ' 537 ' + destination(i) + ' 603 ' + destination(i) + ' m-10 -7 l10 7 -10 7'" />
            </g>
            <g :transform="'translate(0 ' + row(x) + ')'">
              <text x="85" y="7">{{ pose(x) }}</text>
              <text x="380" y="7">{{ i ? 'z > 0' : 'z < 0' }}</text>
              <text x="675" y="7">{{ pose(x) }}</text>
              <g class="probabilities">
                <text x="85" y="32">50%</text><text x="380" y="32">50%</text>
                <text x="675" y="32">{{ 100 * student.prob[i] }}%</text>
              </g>
            </g>
          </g>
        </svg>
        <div class="demo-stat" aria-live="polite" aria-atomic="true">
          <div>Paired MSE <strong>{{ student.mse }}</strong></div>
          <div>Forward KL <strong>{{ student.forward }}</strong></div>
          <div>Reverse KL <strong>{{ student.reverse }}</strong></div>
        </div>
      </div>
    </template>
  </DemoPanel>
</template>

<style scoped>
.demo-controls { justify-content: center; margin: 0 0 6px; }
.comparison { display: grid; grid-template-columns: 760px 270px; gap: 48px; align-items: center; justify-content: center; }
svg { width: 100%; text-anchor: middle; fill: var(--navy); font: 24px Arial, sans-serif; }
.headings { fill: var(--teal); font-weight: 650; }
.probabilities { fill: var(--muted); font: 20px Arial, sans-serif; }
.demo-stat { display: grid; gap: 18px; font-size: 24px; }
.demo-stat div { display: flex; justify-content: space-between; }
</style>
