'use strict';
(() => {
  const subject = document.querySelector('#subject-view');
  const lens = document.querySelector('#lens-view');
  const caption = document.querySelector('#experiment-caption');
  const status = document.querySelector('#reading-status');
  document.querySelectorAll('[data-mode]').forEach(button => button.addEventListener('click', () => {
    const common = button.dataset.mode === 'lens';
    subject.hidden = common;
    lens.hidden = !common;
    document.querySelectorAll('[data-mode]').forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    caption.textContent = common ? '同じ欄で比べると、情報を選ぶ場所が見えます。二つの現象の違いは残ります。' : '題材は異なります。それぞれ、何を選んでいるでしょうか。';
    status.textContent = common ? '共通の問いによる比較表を表示しました。' : '題材による読み方を表示しました。';
  }));
})();
