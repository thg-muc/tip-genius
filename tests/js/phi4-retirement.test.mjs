// Retired models must stay in the shared list for historical statistics.
import assert from 'node:assert/strict'
import { test } from 'node:test'

globalThis.window = globalThis
await import('../../public/js/models.js')
const { modelInfo } = await import('../../public/js/dashboard-data.js')

test('retired Phi-4 is not offered but keeps its historical display identity', () => {
  const id = 'Microsoft-Phi-Medium'
  const phi = globalThis.TIP_GENIUS_MODELS.find((model) => model.value === id)
  assert.equal(phi.offered, false)
  const historical = modelInfo({ models: [{ id, kind: 'llm', active: false }] }, 0)
  assert.equal(historical.name, 'Phi 4 Medium')
  assert.equal(historical.logo, '/images/llm-logos/Microsoft.png')
  assert.equal(historical.active, false)
})
