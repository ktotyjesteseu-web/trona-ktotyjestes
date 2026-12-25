// KTO TY JESTEŚ? – menu mobilne i trzy ostatnie odcinki z YouTube.
(function () {
  var btn = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  if (!window.fetch) return;
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function shortText(s, n) {
    s = String(s || '').replace(/https?:\/\/\S+/g, '').replace(/\s+/g, ' ').trim();
    if (s.length <= n) return s;
    return s.slice(0, s.lastIndexOf(' ', n)) + '…';
  }
  function plDate(iso) {
    try {
      return new Date(iso).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long', year: 'numeric' });
    } catch (e) { return ''; }
  }

  function render(v) {
    return '<a class="ep" href="' + esc(v.url) + '" rel="noopener">' +
      '<div class="thumb"><img src="' + esc(v.thumb) + '" alt="" loading="lazy" width="320" height="180">' +
      '<span class="play" aria-hidden="true">▶ Odtwórz</span></div>' +
      '<div class="body"><h3>' + esc(v.title) + '</h3>' +
      '<p>' + esc(shortText(v.description, 150)) + '</p>' +
      (v.views ? '<time>' + esc(Number(v.views).toLocaleString('pl-PL')) + ' wyświetleń</time>' :
        '<time datetime="' + esc(v.published) + '">' + esc(plDate(v.published)) + '</time>') +
      '</div></a>';
  }
  Array.prototype.forEach.call(document.querySelectorAll('.eps[data-typ]'), function (box) {
    fetch('/odcinki.php?typ=' + encodeURIComponent(box.getAttribute('data-typ')), { headers: { Accept: 'application/json' } })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (data) { if (data && data.length) box.innerHTML = data.slice(0, 3).map(render).join(''); })
      .catch(function () { /* zostaje treść zapasowa z HTML */ });
  });

})();

/* Licznik odwiedzin KTO TY JESTEŚ? – bez ciasteczek, bez adresu IP, bez identyfikatorów.
   Wysyła tylko: adres strony, źródło wejścia (domena polecająca albo znacznik ?z=) i czy to początek wizyty.
   Urządzenia Marka są wyłączone przez /nie-licz-mnie/ (znacznik w pamięci przeglądarki). */
(function () {
  try {
    if (navigator.webdriver || localStorage.getItem("kt-nie-licz") === "1") return;
    if (location.hostname !== "ktotyjestes.eu") return;
    var ref = document.referrer || "", host = "";
    try { host = ref ? new URL(ref).hostname : ""; } catch (e) {}
    var z = new URLSearchParams(location.search).get("z") || "";
    var nowa = host !== location.hostname ? "1" : "0";
    var d = new FormData();
    d.append("p", location.pathname.slice(0, 200)); d.append("h", host.slice(0, 100));
    d.append("z", z.slice(0, 20)); d.append("n", nowa);
    if (navigator.sendBeacon) navigator.sendBeacon("/licz.php", d);
    else fetch("/licz.php", { method: "POST", body: d, keepalive: true });
  } catch (e) {}
})();
