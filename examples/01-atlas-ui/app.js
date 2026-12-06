'use strict';
(() => {
  const $ = selector => document.querySelector(selector);
  const story = window.VIVIA_STORY;
  const panel = $('#view-panel');
  const detail = $('#note-detail');
  const status = $('#results-status');
  const statePanel = $('#state-panel');
  const workspace = $('#workspace');
  const search = $('#search');
  let view = 'cards';
  let selected = 'N01';
  let left = 'N01';
  let right = 'N02';
  let phase = 'ready';
  const positions = {N01:[130,75],N02:[470,75],N03:[470,290],N04:[130,290]};
  function element(tag, text, className) {
    const el = document.createElement(tag);
    if (text !== undefined) el.textContent = text;
    if (className) el.className = className;
    return el;
  }
  function validStory(value) {
    const isRecord = item => item !== null && typeof item === 'object' && !Array.isArray(item);
    const isText = item => typeof item === 'string' && item.trim().length > 0;
    const expectedIds = Object.keys(positions);
    if (!isRecord(value) || value.status !== 'fictional-teaching-material' || !Array.isArray(value.notes) || value.notes.length !== expectedIds.length) return false;
    const ids = value.notes.map(note => isRecord(note) ? note.id : null);
    if (new Set(ids).size !== expectedIds.length || !expectedIds.every(id => ids.includes(id))) return false;
    if (!value.notes.every(note =>
      ['id','title','kind','domain','text','lens','retained','background','reflection'].every(key => isText(note[key])) &&
      Array.isArray(note.tags) && note.tags.every(isText)
    )) return false;
    if (!Array.isArray(value.relations) || !value.relations.every(relation =>
      isRecord(relation) && relation.type === 'association' && ids.includes(relation.source) &&
      ids.includes(relation.target) && isText(relation.label)
    )) return false;
    return isRecord(value.hypothesis) && value.hypothesis.id === 'H01' && value.hypothesis.status === 'unverified' &&
      isText(value.hypothesis.text) && isText(value.hypothesis.limitation);
  }
  function button(text, action, className) {
    const el = element('button', text, className); el.type = 'button'; el.addEventListener('click', action); return el;
  }
  function matchingNotes() {
    const query = search.value.trim().toLocaleLowerCase('ja');
    return story.notes.filter(note => [note.title,note.text,note.domain,...note.tags].join(' ').toLocaleLowerCase('ja').includes(query));
  }
  function noteFor(id) { return story.notes.find(n => n.id === id); }
  function select(id) {
    selected = id;
    render();
    panel.querySelector(`[data-note="${id}"]`)?.focus({preventScroll:true});
  }
  function renderDetail() {
    detail.replaceChildren();
    const note = noteFor(selected);
    if (!note) return;
    const meta = element('p', `${note.id} / ${note.kind}`, 'kicker');
    const title = element('h2', note.title); title.id = 'detail-title';
    const quote = element('blockquote', note.text);
    const dl = element('dl');
    for (const [term, value] of [['観点',note.lens],['残すもの',note.retained],['背景に置くもの',note.background]]) {
      dl.append(element('dt',term),element('dd',value));
    }
    detail.append(meta,title,quote,dl,element('p',note.reflection,'reflection'));
  }
  function renderCards(notes) {
    const grid = element('div',undefined,'note-grid');
    for(const note of notes) {
      const card = button('',()=>select(note.id),'note-card');
      card.dataset.note = note.id;
      card.setAttribute('aria-pressed',String(selected === note.id));
      card.setAttribute('aria-label',`${note.title}の詳細を表示`);
      card.append(element('span',`${note.id} / ${note.domain}`,'card-number'),element('h3',note.title),element('span',note.text,'excerpt'),element('span',note.tags.map(t=>`#${t}`).join('　'),'card-tags'));
      grid.append(card);
    }
    panel.append(grid);
  }
  function renderCompare(notes) {
    const ids = notes.map(n=>n.id);
    if(!ids.includes(left)) left = ids[0];
    if(!ids.includes(right)) right = ids.find(id=>id!==left) || left;
    if(selected!==left && selected!==right) {
      left = selected;
      right = ids.includes(right) && right!==left ? right : ids.find(id=>id!==left) || left;
    }
    const controls = element('div',undefined,'compare-controls');
    for(const [labelText, name, value] of [['左に置くノート','left',left],['右に置くノート','right',right]]) {
      const label = element('label',labelText);
      const selectEl = element('select');selectEl.id=`compare-${name}`;
      for(const note of notes) {const option=element('option',note.title);option.value=note.id;selectEl.append(option);}
      selectEl.value=value;selectEl.addEventListener('change',()=>{if(name==='left')left=selectEl.value;else right=selectEl.value; selected=name==='left'?left:right;render();$('#compare-'+name).focus();});
      label.append(selectEl);controls.append(label);
    }
    panel.append(controls);
    if(left===right) {
      const error=element('p','別のノートを選ぶと、共通点と違いを比べられます。','validation-error');error.setAttribute('role','alert');panel.append(error);return;
    }
    const a=noteFor(left),b=noteFor(right);
    const table=element('table',undefined,'comparison');
    const caption=element('caption','同じ比較軸で、二つのノートを読む','sr-only');
    const head=element('thead');const heading=element('tr');
    for(const text of ['比較する観点',a.title,b.title]){const th=element('th',text);th.scope='col';heading.append(th);}
    head.append(heading);const body=element('tbody');
    for(const [key,label] of [['retained','残すもの'],['lens','見る軸'],['background','背景に置くもの']]){const tr=element('tr');const th=element('th',label);th.scope='row';tr.append(th,element('td',a[key]),element('td',b[key]));body.append(tr);}
    table.append(caption,head,body);panel.append(table,element('p','共通の欄で比べても、光の現象と情報の選択が同じ仕組みになるわけではありません。','comparison-note'));
  }
  function renderRelations(notes) {
    const visible=new Set(notes.map(n=>n.id));
    const wrap=element('div',undefined,'network-wrap');wrap.tabIndex=0;wrap.setAttribute('role','region');wrap.setAttribute('aria-label','ノートの関連図。狭い画面では横へスクロールできます');
    const net=element('div',undefined,'network');
    const ns='http://www.w3.org/2000/svg';const svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 600 370');svg.setAttribute('aria-hidden','true');
    story.relations.forEach((relation,index)=>{
      if(!visible.has(relation.source)||!visible.has(relation.target))return;
      const [x1,y1]=positions[relation.source],[x2,y2]=positions[relation.target];
      const line=document.createElementNS(ns,'line');
      Object.entries({x1,y1,x2,y2,stroke:'currentColor','stroke-width':1.5,opacity:.72}).forEach(([k,v])=>line.setAttribute(k,v));
      svg.append(line);
      // Put diagonal labels before the crossing, preserving stable R numbers
      // when filtering. The full relationship text appears directly below.
      const fraction=x1!==x2 && y1!==y2 ? .35 : .5;
      const x=x1+(x2-x1)*fraction,y=y1+(y2-y1)*fraction;
      const backdrop=document.createElementNS(ns,'rect');
      Object.entries({x:x-17,y:y-13,width:34,height:26,fill:'var(--vds-color-panel, #f5f5ed)'}).forEach(([k,v])=>backdrop.setAttribute(k,v));
      const label=document.createElementNS(ns,'text');
      Object.entries({x,y,'text-anchor':'middle','dominant-baseline':'central','font-size':12,'font-family':'var(--vds-font-mono, monospace)',fill:'currentColor'}).forEach(([k,v])=>label.setAttribute(k,v));
      label.textContent=`R${index+1}`;
      svg.append(backdrop,label);
    });
    net.append(svg);
    for(const note of notes){const n=button('',()=>select(note.id));n.dataset.note=note.id;n.append(element('small',note.id+(selected===note.id?' · 選択中':'')),element('span',note.title));n.style.left=positions[note.id][0]+'px';n.style.top=positions[note.id][1]+'px';n.setAttribute('aria-pressed',String(selected===note.id));net.append(n);}
    wrap.append(net);panel.append(wrap,element('p','線上のR番号は、直下の関係一覧に対応します。線は編集上の比較関係です。因果関係や類似度の大きさを表しません。位置と線の長さにも量的な意味はありません。','network-legend'));
    const list=element('ul',undefined,'small');
    story.relations.forEach((r,index)=>{if(visible.has(r.source)&&visible.has(r.target))list.append(element('li',`R${index+1} — ${noteFor(r.source).title}と${noteFor(r.target).title}：${r.label}`));});
    panel.append(list);
  }
  function showState(kind) {
    phase=kind;statePanel.replaceChildren();statePanel.hidden=false;workspace.hidden=true;
    statePanel.removeAttribute('aria-busy');statePanel.setAttribute('role',kind==='error'||kind==='data-error'?'alert':'status');
    if(kind==='data-error') {
      statePanel.append(element('p','DATA UNAVAILABLE','kicker'),element('h2','教材データを読み込めませんでした'),element('p','教材データが見つからないか、形式が一致していません。ページを再読み込みしてください。解消しない場合は、同じ内容の静的な記事を読めます。'));
      const fallback = element('a','静的な記事を読む');
      fallback.href = '../02-play-article/index.html';
      const alternative = element('p');
      alternative.append(fallback);
      statePanel.append(button('ページを再読み込み',()=>window.location.reload(),'button-primary'),alternative);
      return;
    }
    if(kind==='loading') {statePanel.setAttribute('aria-busy','true');statePanel.append(element('p','READING','kicker'),element('h2','ノートを読み込んでいます'),element('p','これは読込中の表示見本です。通常表示へ戻すとノートを探索できます。'));}
    else if(kind==='error'){statePanel.append(element('p','COULD NOT OPEN','kicker'),element('h2','ノートを表示できませんでした'),element('p','これはエラー時の表示見本です。通常表示へ戻すとノートを探索できます。'));}
    else {statePanel.append(element('p','NO MATCHES','kicker'),element('h2','一致するノートがありません'),element('p','短い語句に変えるか、検索条件を消してみてください。'));}
    statePanel.append(button(kind==='empty'?'検索をクリア':'通常表示へ戻す',()=>{phase='ready';search.value='';render();search.focus();},'button-primary'));
  }
  function render() {
    document.querySelectorAll('[data-view]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.view===view)));
    if(!validStory(story)){showState('data-error');status.textContent='教材データを読み込めませんでした';return;}
    if(phase==='error'||phase==='loading'){showState(phase);return;}
    const notes=matchingNotes();status.textContent=`${notes.length} 件 / 全 ${story.notes.length} 件`;
    if(notes.length===0){showState('empty');return;}
    phase='ready';statePanel.hidden=true;workspace.hidden=false;panel.replaceChildren();
    if(!notes.some(n=>n.id===selected))selected=notes[0].id;
    if(view==='compare')renderCompare(notes);else if(view==='relations')renderRelations(notes);else renderCards(notes);
    renderDetail();
  }
  document.querySelectorAll('[data-view]').forEach(b=>b.addEventListener('click',()=>{view=b.dataset.view;phase='ready';render();}));
  document.querySelectorAll('[data-state]').forEach(b=>b.addEventListener('click',()=>{phase=b.dataset.state;if(phase==='empty'){search.value='見つからない語句';phase='ready';}else search.value='';render();}));
  search.addEventListener('input',()=>{phase='ready';render();});
  if(validStory(story)){$('#hypothesis-text').textContent=story.hypothesis.text;$('#hypothesis-limit').textContent=story.hypothesis.limitation;}
  render();
})();
