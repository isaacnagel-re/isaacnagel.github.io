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
  // Real reviews from The Nagel Team's Google Business Profile, word for word
  // (copied Dec 29 2026). Reviews that were stars only are left out.
  {
    quote: "My husband and I didn’t know where to start when it came to finding a realtor to help us buy our first home. We were so impressed with Scott and his expertise! He took the time to understand what we were looking for while respecting our budget. After going on a number of home tours and not finding the right fit, he was very encouraging and came up with a list of homes for us to see. He helped us understand the complexities of home buying and gave thoughtful advice. We are so appreciative of Scott and his hard work in helping us find the perfect home. Would recommend to any and all!",
    name: "Astrid Valley",
    type: "Bought",
    place: "",
    source: "Google",
    rating: 5
  },
  {
    quote: "Scott was patient, thorough, and a great guide for us first-time homebuyers in a challenging market. He was very responsive and well prepared for each step in the process. It felt more like making a new friend than a business arrangement. Thank you, Scott!",
    name: "Hannah Thoreson",
    type: "Bought",
    place: "",
    source: "Google",
    rating: 5
  },
  {
    quote: "Scott was awesome to work with and made the daunting, first-time home buying process a breeze! We were able to focus on finding the perfect home for our growing family, and we couldn’t have been happier working with Scott and his team!",
    name: "Nicole Buechler",
    type: "Bought",
    place: "",
    source: "Google",
    rating: 5
  },
  {
    quote: "We recently moved to the Minneapolis area from another state for a new job.  Since we had not purchased a home in many years, the housing market was frenzied, and we were up against a deadline, we needed the help of a very competent, seasoned, and knowledgeable realtor.  We asked a longtime friend for a recommendation, and he highly recommended Scott to us.  We were NOT disappointed!  Scott carefully listened to us as we told him what we’d like in a home, and we appreciated his feedback and advice.  In spite of some nail-biting moments during the process, Scott was level-headed and helped us think of options we had not considered.  We love our new home and neighborhood, and we are so grateful for Scott’s help!",
    name: "Carlton Harris",
    type: "Bought",
    place: "",
    source: "Google",
    rating: 5
  },
  {
    quote: "Scott Nagel helped us with our long-distance move from Georgia to the Twin Cities South Metro between November 2020 and January 2021.  He helped us to do some property viewings remotely over video chat, and made time to do an in-person tour of potential homes one weekend on very short notice.  He was very giving of his time when we had an  active negotiation happening over Thanksgiving.  He was very responsive to our questions and concerns during the process and kept us informed proactively.  He offered guidance as a sounding board during some difficult decision-making and tactfully diffused some tense moments during negotiations with the seller, even up to the final walk-through.  Scott also stayed engaged after the purchase to help ensure a few minor loose-ends were taken care of.  Thanks Scott for the job well done!",
    name: "Richard Leboff",
    type: "Bought",
    place: "",
    source: "Google",
    rating: 5
  },
  {
    quote: "Five-Star Review for Scott Nagel – Keller Williams Realty\n\nAs a mortgage professional with over 30 years of experience working alongside hundreds of realtors, I can confidently say that Scott Nagel stands out as one of the most professional, reliable, and client-focused agents I’ve ever had the pleasure of working with.\n\nRecently, I referred my nephew and his fiancée—first-time homebuyers—to Scott. Navigating the home-buying process for the first time can be overwhelming, but Scott made it seamless. His communication was clear and timely, his guidance was thoughtful, and his dedication to finding the perfect home for them was truly impressive. They absolutely love their new home, and I couldn’t be happier with how the transaction was handled.\n\nScott’s integrity, attention to detail, and genuine care for his clients make him a standout in the industry. I wholeheartedly recommend him to anyone looking to buy or sell a home—you’ll be in excellent hands.",
    name: "Vincent Bradford",
    type: "",
    place: "",
    source: "Google",
    rating: 5
  },
  {
    quote: "Their professionalism, knowledge, and dedication truly set them apart. They go above and beyond to make sure their clients feel supported, informed, and confident throughout the entire process. Their communication, attention to detail, and commitment to customer satisfaction are second to none!",
    name: "Jossy Nyangweso",
    type: "",
    place: "",
    source: "Google",
    rating: 5
  },
  {
    quote: "It was an amazing process to have used the Scott Nagel Team.. 2X!  We're grateful for the extra time and care you've invested in us, helping our family land in the perfect spot during the changing season's of life.  If you are reading this.. I truly hope you consider using Scott and his team as I know you'll experience a seamless process.",
    name: "Jim Kirchner",
    type: "",
    place: "",
    source: "Google",
    rating: 5
  },
  {
    quote: "Scott is a consummate professional. He has helped me navigate through 3 challenging home sales. Navigating the process and negotiations very well. He has my full endorsement.",
    name: "Van Ba",
    type: "Sold",
    place: "",
    source: "Google",
    rating: 5
  },
  {
    quote: "My experience working with Scott has been great. He is kind and very easy to talk to. He listens well and provides help wherever he can.",
    name: "Sheila Tripp",
    type: "",
    place: "",
    source: "Google",
    rating: 5
  },
  {
    quote: "Mr. Nagel was wonderful to work with. I will definitely be using him on my next Property purchase!",
    name: "Andrew Swanson",
    type: "",
    place: "",
    source: "Google",
    rating: 5
  },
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
var REVIEWS_MORE_URL = "https://maps.google.com/?cid=16372541237366857381";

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
