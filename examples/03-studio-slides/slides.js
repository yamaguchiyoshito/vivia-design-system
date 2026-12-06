'use strict';
(() => {
  const slides = Array.from(document.querySelectorAll('.slide'));
  const deck = document.querySelector('#deck');
  const previous = document.querySelector('#previous');
  const next = document.querySelector('#next');
  const status = document.querySelector('#page-status');
  const overview = document.querySelector('#overview');
  const requested = /^#slide-([1-5])$/.exec(location.hash);
  let index = requested ? Number(requested[1]) - 1 : 0;
  let all = false;
  function show(newIndex, focus = false) {
    index = Math.min(slides.length - 1, Math.max(0,newIndex));
    slides.forEach((slide,i) => {slide.hidden = !all && i !== index;});
    previous.disabled = index === 0;
    next.disabled = index === slides.length - 1;
    status.textContent = `${index + 1} / ${slides.length}`;
    history.replaceState(null,'',`#slide-${index + 1}`);
    if(focus) slides[index].querySelector('h1,h2').focus({preventScroll:true});
  }
  previous.addEventListener('click',()=>show(index-1));
  next.addEventListener('click',()=>show(index+1));
  overview.addEventListener('click',()=>{all=!all;deck.classList.toggle('all-slides',all);overview.setAttribute('aria-pressed',String(all));overview.textContent=all?'1ページ表示':'全ページ';show(index);});
  document.querySelector('#print').addEventListener('click',()=>window.print());
  document.addEventListener('keydown',event=>{
    if(event.altKey||event.ctrlKey||event.metaKey||['INPUT','TEXTAREA','SELECT'].includes(event.target.tagName))return;
    if(event.key==='ArrowRight'||event.key==='PageDown'){event.preventDefault();show(index+1,true);}
    if(event.key==='ArrowLeft'||event.key==='PageUp'){event.preventDefault();show(index-1,true);}
    if(event.key==='Home'){event.preventDefault();show(0,true);}
    if(event.key==='End'){event.preventDefault();show(slides.length-1,true);}
  });
  show(index);
})();
