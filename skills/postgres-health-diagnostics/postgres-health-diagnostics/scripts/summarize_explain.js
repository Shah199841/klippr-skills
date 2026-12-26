// Summarizes the slowest nodes from EXPLAIN (ANALYZE, FORMAT JSON) output.
export function summarizePlan(planJson, limit = 5) {
  const nodes = [];
  function walk(node) {
    if (!node) return;
    nodes.push({
      type: node['Node Type'],
      relation: node['Relation Name'] || null,
      actualMs: Number(node['Actual Total Time'] || 0),
      actualRows: Number(node['Actual Rows'] || 0),
    });
    for (const child of node.Plans || []) walk(child);
  }
  const root = Array.isArray(planJson) ? planJson[0]?.Plan : planJson?.Plan;
  walk(root);
  return nodes.sort((a, b) => b.actualMs - a.actualMs).slice(0, limit);
}
