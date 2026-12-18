/* ============================================================
   CLIENT REVIEWS: shown on the home page and the About page.

   ADD A REVIEW: copy one { ... } block, paste it into the list
   below, and fill it in. Only use real reviews from real clients,
   word for word, with their permission to show their name.

     quote:  the review text, exactly as the client wrote it
     name:   how the client wants to be shown, e.g. "Sarah M."
     type:   "Bought", "Sold", "Bought & Sold" or "Rented"
     place:  city, e.g. "Minnetonka" (optional, "" to hide)
     source: where it was posted, e.g. "Zillow", "Google" (optional)
     rating: 1 to 5, only if the client left a star rating (optional)

   While this list is empty, the reviews sections stay hidden.
   ============================================================ */
var REVIEWS = [
  // {
  //   quote: "Paste the client's review here.",
  //   name: "First L.",
  //   type: "Bought",
  //   place: "Minnetonka",
  //   source: "Zillow",
  //   rating: 5
  // },
];

/* Link for the "Read more reviews" button (Zillow, Google, etc.).
   Leave "" to hide the button. */
var REVIEWS_MORE_URL = "";

(function () {
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function render() {
    var sections = document.querySelectorAll('[data-reviews]');
    var list = (window.REVIEWS || []).filter(function (r) { return r && r.quote && r.name; });
    var limit;
    sections.forEach(function (section) {
      if (!list.length) { section.hidden = true; return; }
      section.hidden = false;
      limit = parseInt(section.getAttribute('data-reviews'), 10) || list.length;
      var grid = section.querySelector('.reviews-grid');
      grid.innerHTML = '';
      list.slice(0, limit).forEach(function (r) {
        var card = el('figure', 'review-card');
        var top = el('div', 'review-top');
        var mark = el('span', 'review-mark', '\u201C');
        mark.setAttribute('aria-hidden', 'true');
        top.appendChild(mark);
        if (r.rating) {
          var n = Math.max(1, Math.min(5, Math.round(r.rating)));
          var stars = el('span', 'review-stars', '\u2605\u2605\u2605\u2605\u2605'.slice(0, n));
          stars.setAttribute('aria-label', n + ' out of 5 stars');
          stars.setAttribute('role', 'img');
          top.appendChild(stars);
        }
        card.appendChild(top);
        card.appendChild(el('blockquote', 'review-quote', r.quote));
        var cap = el('figcaption', 'review-by');
        var avatar = el('span', 'review-avatar', r.name.trim().charAt(0).toUpperCase());
        avatar.setAttribute('aria-hidden', 'true');
        cap.appendChild(avatar);
        var who = el('span', 'review-who');
        who.appendChild(el('b', null, r.name));
        var meta = [r.type, r.place].filter(Boolean).join(' \u00B7 ');
        if (r.source) meta += (meta ? ' \u00B7 ' : '') + 'via ' + r.source;
        if (meta) who.appendChild(el('small', null, meta));
        cap.appendChild(who);
        card.appendChild(cap);
        grid.appendChild(card);
      });
      var more = section.querySelector('[data-reviews-more]');
      if (more) {
        if (window.REVIEWS_MORE_URL) { more.href = window.REVIEWS_MORE_URL; more.hidden = false; }
        else more.hidden = true;
      }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', render);
  else render();
})();
