// Offline structural check. No workflow code is executed.
const assert = require("node:assert/strict");
const workflow = require("../workflow/agentic-mobility-assistant-workflow-public.json");
const names = new Set(workflow.nodes.map(node => node.name));
assert.equal(names.size, workflow.nodes.length);
let blocks = 0;
for (const [source, branches] of Object.entries(workflow.connections)) {
  assert(names.has(source), source);
  for (const target of Object.values(branches).flat(2)) {
    assert(names.has(target.node), target.node);
  }
}
const AsyncFunction = (async () => {}).constructor;
for (const node of workflow.nodes) {
  if (typeof node.parameters.jsCode === "string") {
    assert.doesNotThrow(() => new AsyncFunction(node.parameters.jsCode), node.name);
    blocks++;
  }
}
console.log(`Checked ${names.size} nodes, connection endpoints and ${blocks} JavaScript blocks.`);
