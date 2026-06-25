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
    main { max-width: 1180px; margin: 0 auto; padding: 40px 24px; }
    h1 { font-size: 44px; margin: 0 0 8px; }
    h2 { margin-top: 0; }
    p { color: #b7c2d8; line-height: 1.5; }
    .grid { display:grid; grid-template-columns: 380px 1fr; gap: 20px; }
    .card { background: #171d2b; border: 1px solid #2b354c; border-radius: 18px; padding: 20px; margin-top: 20px; }
    label { display:block; margin-top: 12px; color:#d7def0; font-weight: 650; }
    input, textarea { width:100%; box-sizing:border-box; padding: 10px 12px; border-radius: 12px; border: 1px solid #39465f; background:#0d111b; color:#fff; font-size: 14px; }
    textarea { min-height: 74px; }
    button { margin-top: 14px; padding: 10px 14px; border:0; border-radius: 12px; background:#4ea1ff; color:#07111f; font-weight: 800; cursor:pointer; }
    button.secondary { background:#2d3a55; color:#dce7ff; }
    table { width:100%; border-collapse: collapse; margin-top: 14px; font-size: 14px; }
    th,td { border-bottom:1px solid #2b354c; padding: 10px; text-align:left; vertical-align:top; }
    th { color:#8fb9ff; }
    .pill { display:inline-block; padding:3px 8px; border-radius:999px; background:#24324d; margin-right:4px; margin-bottom:4px; }
    .muted { color:#94a3bd; }
    .ok { color:#89ffb1; }
    a { color:#8fc2ff; }
  </style>
</head>
<body>
<main>
  <h1>BrandHunter AI</h1>
  <p>Semantic brand discovery with multilingual word sources, mythology, domain checks and a troll resistant naming jury.</p>

  <div class="grid">
    <section class="card">
      <h2>Word Editor</h2>
      <label>Word</label>
      <input id="word" value="Polaris">
      <label>Language</label>
      <input id="language" value="latin">
      <label>Origin</label>
      <input id="origin" value="Astronomy">
      <label>Description</label>
      <textarea id="description">North Star. Symbol for orientation, reliability and guidance.</textarea>
      <label>Meanings comma separated</label>
      <input id="meanings" value="north star,orientation,navigation">
      <label>Categories comma separated</label>
      <input id="categories" value="orientation,navigation,astronomy">
      <label>Emotions comma separated</label>
      <input id="emotions" value="trust:0.95,stability:0.9,safety:0.85">
      <button onclick="saveWord()">Save word</button>
      <button class="secondary" onclick="seedDb()">Init and seed DB</button>
      <div id="editorStatus" class="muted"></div>
    </section>

    <section class="card">
      <h2>Semantic Database</h2>
      <label>Search</label>
      <input id="search" placeholder="orientation, star, trust..." oninput="loadWords()">
      <table id="words"></table>
    </section>
  </div>
</main>

<script>
function splitList(value) {
  return value.split(',').map(x => x.trim()).filter(Boolean);
}

function parseEmotions(value) {
  const out = {};
  for (const part of splitList(value)) {
    const [name, weight] = part.split(':').map(x => x.trim());
    if (name) out[name] = parseFloat(weight || '1');
  }
  return out;
}

async function seedDb() {
  const s = document.getElementById('editorStatus');
  s.textContent = 'Seeding...';
  await fetch('/api/db/init', {method:'POST'});
  const res = await fetch('/api/db/seed', {method:'POST'});
  const data = await res.json();
  s.textContent = `Seed complete. Created ${data.created}.`;
  loadWords();
}

async function saveWord() {
  const payload = {
    word: document.getElementById('word').value,
    language: document.getElementById('language').value,
    origin: document.getElementById('origin').value,
    description: document.getElementById('description').value,
    meanings: splitList(document.getElementById('meanings').value),
    categories: splitList(document.getElementById('categories').value),
    emotions: parseEmotions(document.getElementById('emotions').value),
    sources: ['manual']
  };
  const res = await fetch('/api/words', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload)});
  const data = await res.json();
  document.getElementById('editorStatus').textContent = res.ok ? `Saved ${data.word}.` : `Error: ${data.detail}`;
  loadWords();
}

async function loadWords() {
  const q = document.getElementById('search').value;
  const res = await fetch('/api/words?q=' + encodeURIComponent(q));
  const data = await res.json();
  const table = document.getElementById('words');
  table.innerHTML = '<tr><th>Word</th><th>Meaning</th><th>Categories</th><th>Emotions</th></tr>';
  for (const w of data.results) {
    table.innerHTML += `<tr>
      <td><strong>${w.word}</strong><br><span class="muted">${w.language} · ${w.origin || ''}</span></td>
      <td>${w.meanings.join(', ')}<br><span class="muted">${w.description || ''}</span></td>
      <td>${w.categories.map(c => `<span class="pill">${c}</span>`).join('')}</td>
      <td>${Object.entries(w.emotions).map(([k,v]) => `<span class="pill">${k}: ${v}</span>`).join('')}</td>
    </tr>`;
  }
}
seedDb();
</script>
</body>
</html>
"""
