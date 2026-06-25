def render_index() -> str:
    return """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>BrandHunter AI</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    body { font-family: system-ui, -apple-system, Segoe UI, sans-serif; margin: 0; background: #10141f; color: #eef3ff; }
    main { max-width: 1080px; margin: 0 auto; padding: 48px 24px; }
    h1 { font-size: 48px; margin: 0 0 8px; }
    p { color: #b7c2d8; line-height: 1.5; }
    .card { background: #171d2b; border: 1px solid #2b354c; border-radius: 18px; padding: 24px; margin-top: 24px; }
    label { display:block; margin-top: 14px; color:#d7def0; font-weight: 600; }
    input, textarea { width:100%; box-sizing:border-box; padding: 12px 14px; border-radius: 12px; border: 1px solid #39465f; background:#0d111b; color:#fff; font-size: 15px; }
    button { margin-top: 18px; padding: 12px 18px; border:0; border-radius: 12px; background:#4ea1ff; color:#07111f; font-weight: 800; cursor:pointer; }
    table { width:100%; border-collapse: collapse; margin-top: 22px; font-size: 14px; }
    th,td { border-bottom:1px solid #2b354c; padding: 10px; text-align:left; vertical-align:top; }
    th { color:#8fb9ff; }
    .pill { display:inline-block; padding:3px 8px; border-radius:999px; background:#24324d; margin-right:4px; margin-bottom:4px; }
    .muted { color:#94a3bd; }
    a { color:#8fc2ff; }
  </style>
</head>
<body>
<main>
  <h1>BrandHunter AI</h1>
  <p>Semantic brand discovery with multilingual word sources, mythology, domain checks and a troll resistant naming jury.</p>

  <div class="card">
    <label>Concepts</label>
    <input id="concepts" value="orientation,trust,connection">

    <label>Languages</label>
    <input id="languages" value="de,en,it,es,nordic,greek,celtic">

    <label>Max candidates</label>
    <input id="max" type="number" value="60">

    <button onclick="hunt()">Hunt brands</button>
  </div>

  <div class="card">
    <div id="status" class="muted">Ready.</div>
    <table id="results"></table>
  </div>
</main>

<script>
async function hunt() {
  const status = document.getElementById('status');
  const table = document.getElementById('results');
  status.textContent = 'Hunting...';
  table.innerHTML = '';

  const body = {
    concepts: document.getElementById('concepts').value.split(',').map(x => x.trim()).filter(Boolean),
    languages: document.getElementById('languages').value.split(',').map(x => x.trim()).filter(Boolean),
    max_candidates: parseInt(document.getElementById('max').value || '60'),
    tlds: ['de','com','tech','eu','io'],
    include_suffixes: true,
    include_compounds: true
  };

  const res = await fetch('/api/hunt', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(body) });
  const data = await res.json();
  status.textContent = `${data.count} candidates found.`;

  table.innerHTML = `<tr><th>Name</th><th>Score</th><th>Meaning</th><th>Domains</th><th>Research</th></tr>`;
  for (const r of data.results.slice(0, 40)) {
    const domains = r.domains.map(d => `<span class="pill">${d.domain}: ${d.status}</span>`).join(' ');
    const links = `<a href="${r.research_links.google}" target="_blank">Google</a> · <a href="${r.research_links.dpma}" target="_blank">DPMA</a> · <a href="${r.research_links.euipo}" target="_blank">EUIPO</a>`;
    table.innerHTML += `<tr>
      <td><strong>${r.name}</strong><br><span class="muted">${r.origin}</span></td>
      <td>${r.score}<br><span class="muted">${r.verdict}</span></td>
      <td>${r.meanings.join(', ')}<br><span class="muted">${r.notes.join(', ')}</span></td>
      <td>${domains}</td>
      <td>${links}</td>
    </tr>`;
  }
}
</script>
</body>
</html>
"""
