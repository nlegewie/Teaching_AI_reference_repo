// Filters the cards on a list page by search text, level, and topic.
(function () {
  var box = document.querySelector('.filters');
  if (!box) return;
  var text = box.querySelector('.filter-text');
  var level = box.querySelector('.filter-level');
  var tag = box.querySelector('.filter-tag');
  var count = box.querySelector('.filter-count');
  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));

  function update() {
    var q = text.value.trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (c) {
      var ok = (!q || c.textContent.toLowerCase().indexOf(q) !== -1) &&
        (!level.value || c.dataset.level === level.value) &&
        (!tag.value || (' ' + c.dataset.tags + ' ').indexOf(' ' + tag.value + ' ') !== -1);
      c.hidden = !ok;
      if (ok) shown++;
    });
    count.textContent = shown + ' of ' + cards.length;
  }
  [text, level, tag].forEach(function (el) { el.addEventListener('input', update); });
  update();
})();
