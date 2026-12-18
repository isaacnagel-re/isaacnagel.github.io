(function () {
  // Scroll reveal (same behavior as the rest of the site)
  var els = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window)) {
    els.forEach(function (e) { e.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en, i) {
        if (en.isIntersecting) { setTimeout(function () { en.target.classList.add('in'); }, i * 70); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    els.forEach(function (e) { io.observe(e); });
  }

  // County / lake filter on the hub page
  var chips = document.querySelectorAll('.chip[data-filter]');
  if (!chips.length) return;
  var tiles = document.querySelectorAll('#tiles .tile');
  var empty = document.querySelector('.tiles-empty');

  function apply(filter, push) {
    var shown = 0;
    chips.forEach(function (c) {
      var on = c.getAttribute('data-filter') === filter;
      c.classList.toggle('is-on', on);
      c.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    tiles.forEach(function (t, i) {
      var tags = (t.getAttribute('data-tags') || '').split(' ');
      var match = filter === 'all' || tags.indexOf(filter) !== -1;
      t.classList.remove('is-entering');
      t.classList.toggle('is-hidden', !match);
      // Big "feature" tiles only stay big in the full view
      t.classList.toggle('tile-flat', filter !== 'all');
      if (match) {
        shown++;
        void t.offsetWidth;
        t.style.animationDelay = (shown * 40) + 'ms';
        t.classList.add('is-entering');
      }
    });
    if (empty) empty.hidden = shown > 0;
    if (push && history.replaceState) {
      history.replaceState(null, '', filter === 'all' ? location.pathname : '#' + filter);
    }
  }

  chips.forEach(function (c) {
    c.addEventListener('click', function () { apply(c.getAttribute('data-filter'), true); });
  });

  var start = (location.hash || '').slice(1);
  if (start && document.querySelector('.chip[data-filter="' + start + '"]')) apply(start, false);
})();
