(() => {
  'use strict';
  const disclosure = document.querySelector('.nav-disclosure');
  if (disclosure && window.matchMedia('(max-width: 760px)').matches) disclosure.open = false;
  const input = document.getElementById('doc-search');
  const output = document.getElementById('search-results');
  const prefix = document.currentScript?.dataset.prefix || './';
  const records = Array.isArray(window.VDS_SEARCH) ? window.VDS_SEARCH : [];
  if (!input || !output) return;
  input.addEventListener('input', () => {
    output.replaceChildren();
    const query = input.value.trim().toLocaleLowerCase();
    if (!query) return;
    const terms = query.split(/\s+/);
    const matches = records.map(record => {
      const title = record.title.toLocaleLowerCase();
      const body = record.text.toLocaleLowerCase();
      return {...record, score: terms.every(term => body.includes(term) || title.includes(term)) ? terms.reduce((score, term) => score + (title.includes(term) ? 10 : 1), 0) : 0};
    }).filter(record => record.score > 0).sort((a,b) => b.score-a.score || a.path.localeCompare(b.path));
    const status = document.createElement('p');
    status.textContent = matches.length ? `${matches.length} 件中 ${Math.min(18, matches.length)} 件を表示` : '一致する文書がありません';
    output.append(status);
    matches.slice(0,18).forEach(record => {
      const link = document.createElement('a');
      link.href = prefix + record.path;
      link.textContent = record.title;
      output.append(link);
    });
  });
})();
