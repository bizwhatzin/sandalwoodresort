const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
const clamp = v => Math.min(1, Math.max(0, v));
const ease = t => t < .5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2;
function play(ms, step) {
  let start, id;
  const frame = now => {
    start ??= now;
    const t = clamp((now - start) / ms);
    step(ease(t));
    if (t < 1) id = requestAnimationFrame(frame);
  };
  id = requestAnimationFrame(frame);
  return () => cancelAnimationFrame(id);
}

/* ---- Opening view: drag, swipe, arrow keys or the slider move the same photo ---- */
const look = $("#look"), pan = $("#pan"), photo = $("#look img");
const room = () => look.scrollWidth - look.clientWidth;
const place = () => { look.scrollLeft = room() * pan.value / 100; };
let stopPan = () => {};
pan.addEventListener("input", place);
look.addEventListener("scroll", () => { if (room() > 0) pan.value = look.scrollLeft / room() * 100; });
["pointerdown", "touchstart", "keydown"].forEach(e =>
  $(".hero").addEventListener(e, () => stopPan(), { passive: true, capture: true }));
look.addEventListener("pointerdown", e => {
  if (e.pointerType !== "mouse" || e.button) return;
  const x = e.clientX, from = look.scrollLeft;
  look.setPointerCapture(e.pointerId);
  look.classList.add("drag");
  const move = m => { look.scrollLeft = from - (m.clientX - x); };
  const stop = () => { look.classList.remove("drag"); look.removeEventListener("pointermove", move); };
  look.addEventListener("pointermove", move);
  look.addEventListener("pointerup", stop, { once: true });
  look.addEventListener("pointercancel", stop, { once: true });
});
function openView() {
  if (calm) return place();
  look.scrollLeft = room() * .12;
  stopPan = play(4200, t => { look.scrollLeft = room() * (.12 + .4 * t); });
}
photo.complete ? openView() : photo.addEventListener("load", openView);

/* ---- Header ---- */
const bar = $("#top"), menu = $(".menu");
const setMenu = open => { bar.classList.toggle("open", open); menu.setAttribute("aria-expanded", open); menu.textContent = open ? "Close" : "Menu"; };
menu.addEventListener("click", () => setMenu(!bar.classList.contains("open")));
$$("nav a").forEach(a => a.addEventListener("click", () => setMenu(false)));
addEventListener("keydown", e => { if (e.key === "Escape") setMenu(false); });
const links = $$("nav a[href^='#']").map(a => [a, $(a.getAttribute("href"))]);
const form = $("#enquire");

/* ---- Things that play once when they come into view ---- */
const seen = new IntersectionObserver(items => items.forEach(i => {
  if (!i.isIntersecting) return;
  i.target.classList.add("shown");
  seen.unobserve(i.target);
}), { threshold: .15 });
$$("[data-show]").forEach(e => seen.observe(e));

/* ---- Tea rows behind the route ---- */
let rows = "";
for (let y = -160; y < 900; y += 25) {
  let d = "";
  for (let x = -20; x <= 1460; x += 20) {
    const h = y + 70 * Math.sin(x / 260 + y / 420) + 28 * Math.sin(x / 115 + 1);
    d += (d ? "L" : "M") + x + " " + h.toFixed(1);
  }
  rows += `<path d="${d}"/>`;
}
$("#tea").innerHTML = rows;

/* ---- The road: a car drives from Munnar to the resort as you scroll ---- */
const trip = $("#trip"), road = $("#road"), stops = $$("#trip li");
let way, done, car, dots, marks, length, wide;
function drawRoad() {
  const box = trip.getBoundingClientRect();
  wide = innerWidth > 900;
  const pts = stops.map((li, i) => {
    const r = li.getBoundingClientRect();
    return wide ? [r.left - box.left + 14, i % 2 ? 104 : 52] : [r.left - box.left + 12, r.top - box.top + 14];
  });
  let d = `M${pts[0]}`;
  for (let i = 1; i < pts.length; i++) {
    const [x, y] = pts[i - 1], [X, Y] = pts[i];
    if (wide) { const m = (x + X) / 2; d += `C${m} ${y} ${m} ${Y} ${X} ${Y}`; }
    else { const s = i % 2 ? 12 : -12, h = (Y - y) / 3; d += `C${x + s} ${y + h} ${X + s} ${Y - h} ${X} ${Y}`; }
  }
  road.innerHTML = `<path class="tar" d="${d}"/><path class="done" d="${d}"/>` +
    pts.map((p, i) => `<circle class="stop${i === pts.length - 1 ? " end" : ""}" cx="${p[0]}" cy="${p[1]}" r="9"/>`).join("") +
    `<g class="car"><rect x="-17" y="-9" width="34" height="18" rx="6" fill="#fff"/><rect x="-9" y="-7" width="5" height="14" rx="1.500" fill="#17382a"/><rect x="4" y="-7" width="6" height="14" rx="1.500" fill="#17382a"/></g>`;
  way = road.querySelector(".tar"); done = road.querySelector(".done");
  car = road.querySelector(".car"); dots = [...road.querySelectorAll(".stop")];
  length = way.getTotalLength();
  done.style.strokeDasharray = length;
  const k = wide ? 0 : 1;
  let at = 0;
  marks = pts.map(p => { while (at < length && way.getPointAtLength(at)[k ? "y" : "x"] < p[k] - 1) at += 2; return at; });
  drive();
}
function drive() {
  const r = trip.getBoundingClientRect();
  const t = calm ? 1 : clamp(wide ? (innerHeight * .88 - r.top) / (innerHeight * .5) : (innerHeight * .6 - r.top) / r.height);
  const at = length * t, p = way.getPointAtLength(at);
  const a = way.getPointAtLength(Math.max(0, at - 2)), b = way.getPointAtLength(Math.min(length, at + 2));
  done.style.strokeDashoffset = length - at;
  car.setAttribute("transform", `translate(${p.x} ${p.y}) rotate(${Math.atan2(b.y - a.y, b.x - a.x) * 180 / Math.PI})`);
  car.style.opacity = t === 1 ? 0 : 1;
  dots.forEach((c, i) => {
    const on = at >= marks[i] - 1;
    c.classList.toggle("on", on);
    stops[i].classList.toggle("on", on);
  });
}
new ResizeObserver(drawRoad).observe(trip);

let waiting = false;
function onScroll() {
  waiting = false;
  bar.classList.toggle("solid", scrollY > 60);
  const now = links.filter(([, s]) => s.getBoundingClientRect().top < innerHeight * .4).pop();
  const past = form.getBoundingClientRect().top < innerHeight * .4;
  links.forEach(l => l[0].classList.toggle("here", l === now && !past));
  if (way) drive();
}
addEventListener("scroll", () => { if (!waiting) { waiting = true; requestAnimationFrame(onScroll); } }, { passive: true });
onScroll();

/* ---- Photo strip and viewer ---- */
const strip = $(".strip"), arrows = $$(".arrows button"), shots = $$(".strip button");
const ends = () => {
  arrows[0].disabled = strip.scrollLeft < 5;
  arrows[1].disabled = strip.scrollLeft > strip.scrollWidth - strip.clientWidth - 5;
};
arrows.forEach(b => b.addEventListener("click", () =>
  strip.scrollBy({ left: b.dataset.step * strip.clientWidth * .7, behavior: calm ? "auto" : "smooth" })));
strip.addEventListener("scroll", ends, { passive: true });
new ResizeObserver(ends).observe(strip);
strip.addEventListener("load", ends, true);

const big = $("#big"), bigImg = $("#big > img");
let current = 0;
function show(i) {
  current = (i + shots.length) % shots.length;
  const b = shots[current];
  bigImg.src = b.dataset.full;
  bigImg.alt = $("#cap").textContent = b.querySelector("img").alt;
  $("#count").textContent = `${current + 1} of ${shots.length}`;
  bigImg.classList.remove("turn"); void bigImg.offsetWidth; bigImg.classList.add("turn");
}
shots.forEach((b, i) => b.addEventListener("click", () => { show(i); big.showModal(); }));
$$("[data-turn]").forEach(b => b.addEventListener("click", () => show(current + +b.dataset.turn)));
$("[data-close]").addEventListener("click", () => big.close());
big.addEventListener("keydown", e => {
  if (e.key === "ArrowLeft") show(current - 1);
  if (e.key === "ArrowRight") show(current + 1);
});
let touchX;
big.addEventListener("touchstart", e => { touchX = e.touches[0].clientX; }, { passive: true });
big.addEventListener("touchend", e => {
  const d = e.changedTouches[0].clientX - touchX;
  if (Math.abs(d) > 50) show(current + (d < 0 ? 1 : -1));
});

/* ---- Enquiry form ---- */
const inn = $("#id_check_in"), out = $("#id_check_out"), send = $("#enquire .btn"), summary = $("#summary");
const counts = ["adults", "children", "infants"].map(n => $("#id_" + n));
const some = (n, one, many) => n ? `${n} ${n === 1 ? one : many}` : "";
function sumUp() {
  const nights = Math.round((Date.parse(out.value) - Date.parse(inn.value)) / 864e5);
  const [a, c, i] = counts.map(x => +x.value || 0);
  summary.textContent = nights > 0
    ? [some(nights, "night", "nights"), some(a, "adult", "adults"), some(c, "child", "children"), some(i, "infant", "infants")].filter(Boolean).join(", ")
    : "";
}
counts.forEach(input => {
  const name = input.closest(".field").querySelector("label").textContent;
  const [less, more] = [["\u2212", "Fewer"], ["+", "More"]].map(([sign, word], k) => {
    const b = document.createElement("button");
    b.type = "button"; b.textContent = sign; b.setAttribute("aria-label", `${word}: ${name}`);
    b.addEventListener("click", () => { k ? input.stepUp() : input.stepDown(); input.dispatchEvent(new Event("input", { bubbles: true })); });
    return b;
  });
  input.before(less); input.after(more);
  const limit = () => { less.disabled = +input.value <= +input.min; more.disabled = +input.value >= +input.max; };
  input.addEventListener("input", limit);
  limit();
});
/* Check-out always stays at least one night after check-in. */
function pair(a, b) {
  a.addEventListener("change", () => {
    if (!a.value) return;
    const d = new Date(a.value + "T00:00:00Z");
    d.setUTCDate(d.getUTCDate() + 1);
    b.min = d.toISOString().slice(0, 10);
    if (b.value && b.value < b.min) b.value = b.min;
  });
}
pair(inn, out);

/* The short date form under the opening view fills in the full form. */
const from = $("#from"), to = $("#to");
from.min = inn.min; to.min = out.min;
pair(from, to);
$("#dates").addEventListener("submit", e => {
  e.preventDefault();
  if (from.value) { inn.value = from.value; inn.dispatchEvent(new Event("change")); }
  if (to.value) { out.value = to.value; sumUp(); }
  $("#enquire").scrollIntoView();
  $("#id_name").focus({ preventScroll: true });
});
$("#enquire form").addEventListener("input", sumUp);
inn.addEventListener("change", sumUp);
sumUp();
$("#enquire form").addEventListener("submit", () => { send.disabled = true; send.textContent = "Opening WhatsApp"; });
addEventListener("pageshow", () => { send.disabled = false; send.textContent = "Continue on WhatsApp"; });
