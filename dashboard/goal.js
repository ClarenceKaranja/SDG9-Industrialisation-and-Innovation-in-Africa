/* SDG 9 dashboard. Every figure shown comes from data.js, which src/build.py writes. */
(function () {
  "use strict";
  const { el, lineChart, scatter, bars, countryList, placeList, at, guess, SHAPES, dates } = window.SDGKit;
  const D = window.SDG_DATA, H = D.head;
  const $ = (id) => document.getElementById(id);
  const pct = (v) => `${v.toFixed(1)}%`;
  const get = (id) => D.regions[id] || D.countries[id];

  guess({ shape: SHAPES.coin[0], size: SHAPES.coin[1], columns: 20, truth: H.kenya, near: 2,
    reveal: [`It is about $${H.kenya} of every $100.`, `In 2000 it was about $${H.kenya_2000}.`] });

  /* Two places */
  const first = $("first"), second = $("second");
  for (const s of [first, second]) placeList(s, D, (id, p) => (p.s.made || []).length > 1 && (p.s.net || []).length > 1);
  let made, net;
  function draw() {
    const ids = [...new Set([first.value, second.value])];
    $("says").replaceChildren(...ids.map((id) => { const p = get(id), m = p.s.made[p.s.made.length - 1], n = p.s.net[p.s.net.length - 1];
      return el("span", {}, el("b", {}, p.name), `: manufacturing was ${pct(m[1])} of the economy in ${m[0]}, and ${pct(n[1])} of people used the internet in ${n[0]}.`); }));
    const series = (key) => ids.map((id, i) => ({ name: get(id).name, colour: i ? "var(--c2)" : "var(--c1)", values: get(id).s[key] }));
    const names = ids.map((id) => get(id).name).join(" and "), base = { from: H.first, to: H.last, height: 290, format: pct, tick: (t) => `${t}%` };
    /* The latest year that every chosen place has a figure for. */
    const latest = (key) => get(ids[0]).s[key].map((v) => v[0]).filter((y) => ids.every((id) => at(get(id).s[key], y) !== null)).pop();
    const a = { ...base, series: series("made"), rest: latest("made"), max: Math.max(20, ...series("made").flatMap((s) => s.values.map((v) => v[1]))), label: `Manufacturing as a share of the economy since ${H.first}: ${names}.` };
    const b = { ...base, series: series("net"), rest: latest("net"), max: 100, label: `Share of people who use the internet since ${H.first}: ${names}.` };
    if (made) { made.update(a); net.update(b); } else { made = lineChart($("made"), a); net = lineChart($("net"), b); }
  }
  first.value = "KEN"; second.value = "VNM";
  first.addEventListener("change", draw); second.addEventListener("change", draw); draw();

  /* Then against now */
  const dots = Object.entries(D.countries).map(([id, c]) => ({ id, name: c.name, x: at(c.s.made, H.first), y: at(c.s.made, H.year), colour: c.region === "SSF" ? "var(--c2)" : "var(--c1)" })).filter((p) => p.x !== null && p.y !== null);
  const top = Math.ceil(Math.max(...dots.flatMap((p) => [p.x, p.y])) / 10) * 10, steps = Array.from({ length: top / 10 + 1 }, (_, i) => i * 10);
  const country = $("country"), names = Object.fromEntries(Object.entries(D.regions).map(([k, r]) => [k, r.name]));
  countryList(country, D.countries, names, (id) => dots.some((p) => p.id === id));
  const plot = scatter($("scatter"), { points: dots, chosen: "KEN", x: [0, top], y: [0, top], xTicks: steps, yTicks: steps, xTick: (t) => `${t}%`, yTick: (t) => `${t}%`, line: [[0, 0], [top, top]],
    xName: `Manufacturing share in ${H.first} (up: in ${H.year})`, key: [["Sub-Saharan Africa", "var(--c2)"], ["Other countries", "var(--c1)"]],
    describe: (p) => `${pct(p.x)} of the economy in ${H.first} and ${pct(p.y)} in ${H.year}.`,
    columns: [["Country", (p) => p.name], [String(H.first), (p) => pct(p.x)], [String(H.year), (p) => pct(p.y)]],
    label: `Manufacturing share of the economy by country, ${H.first} against ${H.year}.`, onPick: (id) => { country.value = id; plot.update({ chosen: id }); } });
  country.value = "KEN"; country.addEventListener("change", () => plot.update({ chosen: country.value }));

  bars($("research"), { rows: D.research.map(([id, n, year, v]) => ({ name: `${n}, ${year}`, strong: id === "KEN", values: [{ value: v, text: `${v.toFixed(2)}%`, colour: "var(--c3)" }] })) });

  $("dates").textContent = dates(D.sources);
})();
