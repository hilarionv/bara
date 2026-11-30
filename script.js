document.addEventListener('DOMContentLoaded', function () {
    var galleries = document.querySelectorAll('.case-photos');

    galleries.forEach(function (gallery) {
        // Empaqueter la galerie dans un conteneur positionné pour placer la flèche par-dessus
        var wrap = document.createElement('div');
        wrap.className = 'case-photos-wrap';
        gallery.parentNode.insertBefore(wrap, gallery);
        wrap.appendChild(gallery);

        var arrow = document.createElement('button');
        arrow.className = 'case-arrow';
        arrow.type = 'button';
        arrow.setAttribute('aria-label', 'Voir la photo suivante');
        arrow.innerHTML = '›';
        wrap.appendChild(arrow);

        arrow.addEventListener('click', function () {
            gallery.scrollBy({ left: gallery.clientWidth * 0.75, behavior: 'smooth' });
        });

        // Cacher la flèche une fois arrivé tout à droite
        gallery.addEventListener('scroll', function () {
            var atEnd = gallery.scrollLeft + gallery.clientWidth >= gallery.scrollWidth - 10;
            arrow.style.opacity = atEnd ? '0' : '1';
        });
    });
});

/* ── Évolution 2026 : apparitions, filtres, visionneuse ── */
document.addEventListener('DOMContentLoaded', function () {

    // Apparition discrète au scroll
    var revealEls = document.querySelectorAll('.reveal');
    if ('IntersectionObserver' in window) {
        var io = new IntersectionObserver(function (entries) {
            entries.forEach(function (en) {
                if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
            });
        }, { rootMargin: '0px 0px -8% 0px' });
        revealEls.forEach(function (el) { io.observe(el); });
    } else {
        revealEls.forEach(function (el) { el.classList.add('in'); });
    }

    // Filtres du portfolio (+ lien direct : portfolio.html#cat-video)
    var filterBtns = document.querySelectorAll('.pf-filter');
    var cards = document.querySelectorAll('.pf-grid .pf-card');
    function applyFilter(cat) {
        filterBtns.forEach(function (b) { b.classList.toggle('active', b.dataset.filter === cat); });
        cards.forEach(function (c) {
            var show = cat === 'all' || c.dataset.cat.split(' ').indexOf(cat) !== -1;
            c.hidden = !show;
            if (show) { c.classList.add('in'); }
        });
    }
    filterBtns.forEach(function (b) {
        b.addEventListener('click', function () {
            applyFilter(b.dataset.filter);
            history.replaceState(null, '', b.dataset.filter === 'all' ? location.pathname : '#cat-' + b.dataset.filter);
        });
    });
    var m = location.hash.match(/^#cat-(\w+)/);
    if (m && filterBtns.length && document.querySelector('.pf-filter[data-filter="' + m[1] + '"]')) {
        applyFilter(m[1]);
        document.getElementById('projets').scrollIntoView();
    }

    // Visionneuse d'images (pages projets)
    var imgs = Array.prototype.slice.call(document.querySelectorAll('.pj-gallery img'));
    if (!imgs.length) return;
    var lb = document.createElement('div');
    lb.className = 'lb';
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-modal', 'true');
    lb.innerHTML = '<img alt=""><button type="button" class="lb-close" aria-label="Fermer">×</button>' +
        '<button type="button" class="lb-prev" aria-label="Image précédente">‹</button>' +
        '<button type="button" class="lb-next" aria-label="Image suivante">›</button>';
    document.body.appendChild(lb);
    var lbImg = lb.querySelector('img'), current = 0;
    function show(i) {
        current = (i + imgs.length) % imgs.length;
        lbImg.src = imgs[current].currentSrc || imgs[current].src;
        lbImg.alt = imgs[current].alt;
    }
    function close() { lb.classList.remove('open'); document.body.style.overflow = ''; }
    imgs.forEach(function (img, i) {
        img.addEventListener('click', function () { show(i); lb.classList.add('open'); document.body.style.overflow = 'hidden'; });
    });
    lb.querySelector('.lb-close').addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', function (e) { e.stopPropagation(); show(current - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function (e) { e.stopPropagation(); show(current + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) {
        if (!lb.classList.contains('open')) return;
        if (e.key === 'Escape') close();
        if (e.key === 'ArrowRight') show(current + 1);
        if (e.key === 'ArrowLeft') show(current - 1);
    });
    var x0 = null;
    lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) {
        if (x0 === null) return;
        var dx = e.changedTouches[0].clientX - x0;
        if (Math.abs(dx) > 50) show(current + (dx < 0 ? 1 : -1));
        x0 = null;
    });
});
