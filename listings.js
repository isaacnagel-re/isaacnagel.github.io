/* ============================================================
   FEATURED LISTINGS: shown on /listings and on the home page.

   ADD A LISTING: copy one { ... } block, paste it at the TOP of the
   list below, and fill it in. Put its photos in
   /images/listings/<slug>/ named card.jpg (800x600 crop of the cover)
   and 1.jpg, 2.jpg, 3.jpg ... (about 1200px wide, compressed).

   REMOVE A LISTING: delete its block, or change status to
   "Pending" or "Sold" to keep it on the page with a badge
   (sold homes move to a "Recently sold" section).

     slug:     folder name for the photos, e.g. "3831-grand-ave-s"
     status:   "Active", "Coming Soon", "Pending" or "Sold"
     badge:    optional extra tag, e.g. "Price improved" ("" for none)
     price:    list price as a number (sold price once it closes)
     address:  street address
     city:     city, state and ZIP
     area:     short neighborhood or area line
     type:     e.g. "Fourplex", "Condo", "Single-family"
     beds, baths, sqft, year: numbers or text ("" to hide)
     hoa:      monthly HOA dues as a number (0 or "" to hide)
     mls:      NorthstarMLS number
     photos:   how many numbered photos are in the folder
     photoAlt: one short description per photo (optional)
     summary:  a few sentences about the home
     features: short bullet points
   ============================================================ */
var LISTINGS = [
  {
    slug: "3831-grand-ave-s",
    status: "Active",
    badge: "Income property",
    price: 625000,
    address: "3831 Grand Ave S",
    city: "Minneapolis, MN 55409",
    area: "South Minneapolis",
    type: "Fourplex",
    beds: 7,
    baths: 4,
    sqft: 3444,
    year: 1915,
    hoa: 0,
    mls: "7138181",
    photos: 8,
    photoAlt: [
      "Front of the fourplex with a big shade tree",
      "Front steps and two levels of covered porches",
      "Covered front porch",
      "Living room with original woodwork and hardwood floors",
      "Dining room with built-in buffet",
      "Living and dining rooms",
      "Kitchen and built-in hutch",
      "Bathroom with clawfoot tub"
    ],
    summary: "A classic 1915 fourplex in South Minneapolis with three of four units rented and the fourth vacant and ready for a new tenant or an owner-occupant. The basement already has a kitchen and a bathroom, so there's room to add a fifth unit.",
    features: [
      "Three 2-bedroom units and one 1-bedroom unit",
      "Hardwood floors, original woodwork and big front porches",
      "Basement with kitchen and bath, potential 5th unit",
      "Off-street parking for 4, shared laundry and storage lockers",
      "Tenants pay their own utilities",
      "Conventional, FHA and VA financing welcome"
    ]
  },
  {
    slug: "2800-hillsboro-ave-n-214",
    status: "Active",
    badge: "Price improved",
    price: 109900,
    address: "2800 Hillsboro Ave N #214",
    city: "New Hope, MN 55427",
    area: "New Hope",
    type: "Condo",
    beds: 2,
    baths: 1.5,
    sqft: 998,
    year: 1970,
    hoa: 669,
    mls: "7138365",
    photos: 10,
    photoAlt: [
      "Condo building and lawn",
      "Building entrance",
      "Dining area and kitchen with wood floors",
      "Kitchen with oak cabinets",
      "Living room with balcony door",
      "Private balcony overlooking the trees",
      "Updated bathroom",
      "Updated full bathroom",
      "Heated outdoor pool",
      "Patio with grills and picnic tables by the pool"
    ],
    summary: "An updated two-bedroom condo with a private balcony and a heated underground parking stall. Both bathrooms have been remodeled, and the seller has paid the special assessment. The building has a heated outdoor pool, sauna, fitness room and tennis court.",
    features: [
      "Remodeled bathrooms and wood floors in the kitchen and dining area",
      "Private balcony with a tree view",
      "Heated underground parking stall",
      "Special assessment paid by the seller",
      "Pool, sauna, fitness room, tennis court and party room",
      "Rentals allowed, close to Hwy 169 and 694"
    ]
  }
];

(function () {
  var ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  var PREV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg>';
  var NEXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>';
  var CAM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>';
  var CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function money(n) { return '$' + Number(n).toLocaleString('en-US'); }
  function num(n) { return typeof n === 'number' ? n.toLocaleString('en-US') : esc(n); }
  function photo(l, i) { return '/images/listings/' + l.slug + '/' + i + '.jpg'; }
  function alt(l, i) { return (l.photoAlt && l.photoAlt[i - 1]) || (l.address + ', photo ' + i); }
  function statusClass(s) { return 'st-' + String(s || 'Active').toLowerCase().replace(/[^a-z]+/g, '-'); }
  function smsLink(l) {
    var body = 'Hi Isaac, I\'d like to see ' + l.address + ', ' + l.city + '.';
    return 'sms:9524666356?&body=' + encodeURIComponent(body);
  }
  function mailLink(l) {
    return 'mailto:IsaacNagel@KW.com?subject=' + encodeURIComponent('Showing request: ' + l.address) +
      '&body=' + encodeURIComponent('Hi Isaac,\n\nI\'d like to learn more about ' + l.address + ', ' + l.city + ' (MLS #' + l.mls + ').\n\n');
  }
  function stats(l) {
    var out = [];
    if (l.beds !== '' && l.beds != null) out.push('<li><b>' + num(l.beds) + '</b> bd</li>');
    if (l.baths !== '' && l.baths != null) out.push('<li><b>' + num(l.baths) + '</b> ba</li>');
    if (l.sqft) out.push('<li><b>' + num(l.sqft) + '</b> sq ft</li>');
    if (l.type) out.push('<li>' + esc(l.type) + '</li>');
    return '<ul class="lx-stats">' + out.join('') + '</ul>';
  }
  function tags(l) {
    var s = l.status || 'Active';
    return '<span class="lx-tags"><span class="lx-tag ' + statusClass(s) + '">' + esc(s === 'Sold' ? 'Sold' : s) + '</span>' +
      (l.badge && s !== 'Sold' ? '<span class="lx-tag lx-tag-gold">' + esc(l.badge) + '</span>' : '') + '</span>';
  }

  /* ---------- Home page teaser: compact cards ---------- */
  function teaserCard(l) {
    return '<a class="lx-mini" href="/listings#' + esc(l.slug) + '">' +
      '<span class="lx-mini-img"><img src="/images/listings/' + esc(l.slug) + '/card.jpg" alt="' + esc(alt(l, 1)) + '" width="800" height="600" loading="lazy" decoding="async">' + tags(l) + '</span>' +
      '<span class="lx-mini-body">' +
        '<span class="lx-price">' + money(l.price) + '</span>' +
        '<span class="lx-addr">' + esc(l.address) + '</span>' +
        '<span class="lx-city">' + esc(l.city) + '</span>' +
        stats(l) +
        '<span class="arrow">See details ' + ARROW + '</span>' +
      '</span></a>';
  }

  /* ---------- Listings page: full cards with a photo slider ---------- */
  function fullCard(l, idx) {
    var slides = '';
    for (var i = 1; i <= l.photos; i++) {
      slides += '<img src="' + photo(l, i) + '" alt="' + esc(alt(l, i)) + '" width="1200" height="800"' +
        (i === 1 ? (idx === 0 ? ' fetchpriority="high"' : '') : ' loading="lazy"') + ' decoding="async" data-i="' + (i - 1) + '">';
    }
    var feats = (l.features || []).map(function (f) { return '<li>' + CHECK + '<span>' + esc(f) + '</span></li>'; }).join('');
    var facts = [];
    if (l.year) facts.push('<div><dt>Built</dt><dd>' + esc(l.year) + '</dd></div>');
    if (l.hoa) facts.push('<div><dt>HOA</dt><dd>' + money(l.hoa) + '/mo</dd></div>');
    if (l.area) facts.push('<div><dt>Area</dt><dd>' + esc(l.area) + '</dd></div>');
    if (l.mls) facts.push('<div><dt>MLS #</dt><dd>' + esc(l.mls) + '</dd></div>');
    var sold = l.status === 'Sold';
    var ctas = sold
      ? '<a class="btn btn-navy" href="/sell">What\'s my home worth? ' + ARROW + '</a>'
      : '<a class="btn btn-gold" href="' + smsLink(l) + '">Schedule a showing ' + ARROW + '</a>' +
        '<a class="btn btn-outline-navy" href="tel:9524666356">Call (952) 466-6356</a>' +
        '<a class="btn btn-outline-navy" href="' + mailLink(l) + '">Email me</a>';
    return '<article class="lx-card reveal" id="' + esc(l.slug) + '">' +
      '<div class="lx-gallery" data-count="' + l.photos + '">' +
        '<div class="lx-track" tabindex="0" aria-label="Photos of ' + esc(l.address) + '">' + slides + '</div>' +
        tags(l) +
        '<button type="button" class="lx-nav lx-prev" aria-label="Previous photo">' + PREV + '</button>' +
        '<button type="button" class="lx-nav lx-next" aria-label="Next photo">' + NEXT + '</button>' +
        '<button type="button" class="lx-count" aria-label="View all photos full screen">' + CAM + '<span>1</span> / ' + l.photos + '</button>' +
      '</div>' +
      '<div class="lx-info">' +
        '<div class="lx-price-row"><span class="lx-price">' + money(l.price) + '</span>' + (sold ? '<span class="lx-sold-note">Sold price</span>' : '') + '</div>' +
        '<h2 class="lx-addr">' + esc(l.address) + '</h2>' +
        '<div class="lx-city">' + esc(l.city) + '</div>' +
        stats(l) +
        '<p class="lx-summary">' + esc(l.summary) + '</p>' +
        '<ul class="lx-feats">' + feats + '</ul>' +
        '<dl class="lx-facts">' + facts.join('') + '</dl>' +
        '<div class="lx-ctas">' + ctas + '</div>' +
        (sold ? '' : '<a class="lx-calc" href="/calculator?price=' + l.price + '">Estimate my monthly payment ' + ARROW + '</a>') +
        '<p class="lx-courtesy">Listed by Isaac Nagel, Keller Williams Premier Realty Lake Minnetonka.</p>' +
      '</div>' +
    '</article>';
  }

  function initGallery(g) {
    var track = g.querySelector('.lx-track');
    var imgs = track.querySelectorAll('img');
    var counter = g.querySelector('.lx-count span');
    var n = imgs.length;
    function current() { return Math.round(track.scrollLeft / track.clientWidth); }
    function go(i) { i = (i + n) % n; track.scrollTo({ left: i * track.clientWidth, behavior: 'smooth' }); }
    g.querySelector('.lx-prev').addEventListener('click', function () { go(current() - 1); });
    g.querySelector('.lx-next').addEventListener('click', function () { go(current() + 1); });
    track.addEventListener('scroll', function () { counter.textContent = current() + 1; }, { passive: true });
    track.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(current() - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); go(current() + 1); }
    });
    function open() { lightbox(imgs, current()); }
    g.querySelector('.lx-count').addEventListener('click', open);
    imgs.forEach(function (im) { im.addEventListener('click', open); });
  }

  /* ---------- Full-screen photo viewer ---------- */
  var lb, lbImg, lbCap, lbList, lbIdx;
  function lightbox(imgs, start) {
    if (!lb) {
      lb = document.createElement('div');
      lb.className = 'lx-lightbox';
      lb.setAttribute('role', 'dialog');
      lb.setAttribute('aria-modal', 'true');
      lb.setAttribute('aria-label', 'Photo viewer');
      lb.innerHTML = '<button type="button" class="lx-lb-close" aria-label="Close">&times;</button>' +
        '<button type="button" class="lx-nav lx-prev" aria-label="Previous photo">' + PREV + '</button>' +
        '<figure><img alt=""><figcaption></figcaption></figure>' +
        '<button type="button" class="lx-nav lx-next" aria-label="Next photo">' + NEXT + '</button>';
      document.body.appendChild(lb);
      lbImg = lb.querySelector('img');
      lbCap = lb.querySelector('figcaption');
      lb.querySelector('.lx-prev').addEventListener('click', function () { show(lbIdx - 1); });
      lb.querySelector('.lx-next').addEventListener('click', function () { show(lbIdx + 1); });
      lb.querySelector('.lx-lb-close').addEventListener('click', close);
      lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
      document.addEventListener('keydown', function (e) {
        if (!lb.classList.contains('open')) return;
        if (e.key === 'Escape') close();
        if (e.key === 'ArrowLeft') show(lbIdx - 1);
        if (e.key === 'ArrowRight') show(lbIdx + 1);
      });
    }
    lbList = imgs;
    show(start);
    lb.classList.add('open');
    document.documentElement.style.overflow = 'hidden';
    lb.querySelector('.lx-lb-close').focus();
  }
  function show(i) {
    lbIdx = (i + lbList.length) % lbList.length;
    lbImg.src = lbList[lbIdx].src;
    lbImg.alt = lbList[lbIdx].alt;
    lbCap.textContent = lbList[lbIdx].alt + '  ·  ' + (lbIdx + 1) + ' of ' + lbList.length;
  }
  function close() { lb.classList.remove('open'); document.documentElement.style.overflow = ''; }

  function render() {
    var all = (window.LISTINGS || []).filter(function (l) { return l && l.slug && l.address; });
    var open = all.filter(function (l) { return l.status !== 'Sold'; });
    var sold = all.filter(function (l) { return l.status === 'Sold'; });

    document.querySelectorAll('[data-listings="teaser"]').forEach(function (section) {
      if (!open.length) { section.hidden = true; return; }
      section.hidden = false;
      var limit = parseInt(section.getAttribute('data-limit'), 10) || 3;
      section.querySelector('.lx-mini-grid').innerHTML = open.slice(0, limit).map(teaserCard).join('');
    });

    var full = document.querySelector('[data-listings="full"]');
    if (full) {
      full.innerHTML = open.length ? open.map(fullCard).join('') :
        '<p class="lx-empty">No active listings right now. Check back soon, or <a href="/buyer">tell me what you\'re looking for</a> and I\'ll send you homes that fit.</p>';
      var soldWrap = document.querySelector('[data-listings="sold"]');
      if (soldWrap) {
        soldWrap.hidden = !sold.length;
        soldWrap.querySelector('.lx-list').innerHTML = sold.map(fullCard).join('');
      }
      document.querySelectorAll('.lx-gallery').forEach(initGallery);
      if (location.hash) {
        var target = document.getElementById(location.hash.slice(1));
        if (target) setTimeout(function () { target.scrollIntoView(); }, 50);
      }
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', render);
  else render();
})();
