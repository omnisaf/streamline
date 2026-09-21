// Paste-run inside the Avenue tab (javascript_tool). Needs avenue_receiver.py running on :8765.
// 1. Lists every file in every Fall 2026 course.  2. Downloads the ones that are new or changed
// since the last sync.  3. Saves toc-latest.json + news-latest.json.  Returns a short summary.
// Wrapped in an async function so it can be re-run in the same tab.
await (async () => {
  const TERM = '2269';
  const F = {'4TL4': '4TL4-dsp', '4SS3': '4SS3-smart-systems', '4A03': '4A03-ethics', '4OI6A': '4OI6A-design', '4SL4': '4SL4-ml'};
  const R = 'http://127.0.0.1:8765';
  const save = (path, body) => fetch(R + '/save?path=' + encodeURIComponent(path), {method: 'POST', body});
  const folderOf = code => F[Object.keys(F).find(k => code.includes(k))];
  
  const enr = await (await fetch('/d2l/api/lp/1.63/enrollments/myenrollments/?orgUnitTypeId=3&pageSize=200')).json();
  const courses = enr.Items.filter(i => (i.OrgUnit.Code || '').includes(TERM)).map(i => ({ou: i.OrgUnit.Id, code: i.OrgUnit.Code}));
  const state = (await (await fetch(R + '/state')).json()).topics || {};
  const all = [], news = {};
  for (const c of courses) {
    const toc = await (await fetch(`/d2l/api/le/1.97/${c.ou}/content/toc`)).json();
    const walk = (mods, path) => { for (const m of mods) { const p = path.concat(m.Title);
      for (const t of (m.Topics || [])) all.push({ou: c.ou, folder: folderOf(c.code), path: p.join(' / '), title: t.Title, id: t.TopicId,
        type: t.TypeIdentifier, fn: decodeURIComponent((t.Url || '').split('/').pop() || ''), mod: t.LastModifiedDate, hidden: t.IsHidden});
      walk(m.Modules || [], p); } };
    walk(toc.Modules, []);
    const n = await (await fetch(`/d2l/api/le/1.97/${c.ou}/news/`)).json();
    news[c.code] = n.map(i => ({id: i.Id, title: i.Title, date: i.StartDate, text: i.Body.Text}));
  }
  const todo = all.filter(t => t.type === 'File' && (!state[t.id] || state[t.id].mod !== t.mod));
  let ok = 0;
  for (const t of todo) {
    const b = await (await fetch(`/d2l/api/le/1.97/${t.ou}/content/topics/${t.id}/file?stream=true`)).blob();
    const rel = `${t.folder}/materials/${t.path.split(' / ').join('/')}/${t.fn}`;
    if ((await save(rel, b)).ok) ok++;
  }
  await save('_avenue-meta/toc-latest.json', new Blob([JSON.stringify(all, null, 1)]));
  await save('_avenue-meta/news-latest.json', new Blob([JSON.stringify(news, null, 1)]));
  return `files: ${all.filter(t => t.type === 'File').length} · new/changed: ${todo.length} · saved: ${ok}\n` +
    todo.map(t => `${t.folder} | ${t.fn}`).join('\n');
})();
