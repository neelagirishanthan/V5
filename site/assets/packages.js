// Décor packages page: scroll reveal, active level tab, and the photo viewer.
document.documentElement.classList.add("js");

const reveals = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { rootMargin: "0px 0px -8% 0px" });
  reveals.forEach((el) => io.observe(el));

  const tabs = [...document.querySelectorAll(".tier-tabs a")];
  const spy = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) tabs.forEach((t) => t.classList.toggle("active", t.getAttribute("href") === "#" + e.target.id));
    });
  }, { rootMargin: "-45% 0px -50% 0px" });
  document.querySelectorAll(".tier-sec").forEach((s) => spy.observe(s));
} else {
  reveals.forEach((el) => el.classList.add("in"));
}

// Lightbox
const lb = document.getElementById("lightbox");
if (lb) {
  const items = [...document.querySelectorAll(".ph-open")];
  const img = lb.querySelector("img");
  const tier = lb.querySelector("figcaption b");
  const cap = lb.querySelector("figcaption span");
  let i = 0, last = null;
  const show = (n) => {
    i = (n + items.length) % items.length;
    const it = items[i];
    img.src = it.dataset.full; img.alt = it.querySelector("img").alt;
    tier.textContent = it.dataset.tier + " décor";
    cap.textContent = it.dataset.cap;
    img.style.animation = "none"; img.offsetHeight; img.style.animation = "";
  };
  const open = (n) => { last = document.activeElement; show(n); lb.hidden = false; document.body.style.overflow = "hidden"; lb.querySelector(".lb-close").focus(); };
  const close = () => { lb.hidden = true; document.body.style.overflow = ""; img.removeAttribute("src"); if (last) last.focus(); };
  items.forEach((it, n) => it.addEventListener("click", () => open(n)));
  lb.querySelector(".lb-close").addEventListener("click", close);
  lb.querySelector(".lb-prev").addEventListener("click", () => show(i - 1));
  lb.querySelector(".lb-next").addEventListener("click", () => show(i + 1));
  lb.addEventListener("click", (e) => { if (e.target === lb) close(); });
  document.addEventListener("keydown", (e) => {
    if (lb.hidden) return;
    if (e.key === "Escape") close();
    if (e.key === "ArrowLeft") show(i - 1);
    if (e.key === "ArrowRight") show(i + 1);
  });
  let x0 = null;
  lb.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener("touchend", (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) show(dx < 0 ? i + 1 : i - 1);
  });
}
