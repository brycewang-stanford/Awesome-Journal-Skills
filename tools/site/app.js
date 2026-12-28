// Search on the home page, copy buttons everywhere. No dependencies.
(() => {
  "use strict";

  const copy = async (button, text, done) => {
    const label = button.textContent;
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      const area = document.createElement("textarea");
      area.value = text;
      document.body.append(area);
      area.select();
      document.execCommand("copy");
      area.remove();
    }
    button.textContent = done;
    setTimeout(() => { button.textContent = label; }, 1600);
  };

  document.querySelectorAll(".copy button").forEach((button) => {
    button.addEventListener("click", () => {
      if (button.textContent !== button.dataset.done) {
        copy(button, button.previousElementSibling.textContent, button.dataset.done);
      }
    });
  });

  const box = document.getElementById("q");
  if (!box) return;

  const results = document.getElementById("results");
  const hits = document.getElementById("hits");
  const count = document.getElementById("count");
  const none = document.getElementById("none");
  const more = document.getElementById("more");
  const text = JSON.parse(results.dataset.text);
  const { root, lang } = results.dataset;
  const STEP = 30;
  let venues = null;
  let shown = STEP;

  const clean = (s) => s.toLowerCase().normalize("NFKC").replace(/[《》]/g, "").replace(/&/g, " and ")
    .replace(/[^\p{L}\p{N}]+/gu, " ").trim().replace(/^the (?=.)/, "");

  const load = () => {
    venues ??= fetch(`${root}static/venues.json`).then((r) => r.json()).then((rows) => rows.map(
      ([id, label, names, kind, full, top, plugin, cover, mark, field]) =>
        ({ id, label, names: names.map(clean), kind, full, top, plugin, cover, mark, field: clean(field) })));
    return venues;
  };

  // Exact name or acronym first, then the start of a name, the start of a word; then the discipline, then mid-word.
  const score = (venue, query, words) => {
    const han = /\p{Script=Han}/u.test(query);
    let best = 0;
    for (const name of venue.names) {
      if (name === query) return 100;
      if (name.startsWith(query)) best = Math.max(best, 80);
      else if (` ${name}`.includes(` ${query}`)) best = Math.max(best, 60);
      else if (han && name.includes(query)) best = Math.max(best, 40);
      else if (words.length > 1 && words.every((w) => ` ${name}`.includes(` ${w}`))) best = Math.max(best, 30);
    }
    if (best) return best;
    const start = ` ${venue.field}`.includes(` ${query}`);
    if (start || (han && venue.field.includes(query))) return 10;
    return query.length > 2 && venue.names.some((name) => name.includes(query)) ? 5 : 0;
  };

  const row = (venue) => {
    const item = document.createElement("li");
    let cover;
    if (venue.cover) {
      cover = document.createElement("img");
      cover.src = `${root}covers/${venue.cover}.png`;
      cover.alt = "";
      cover.loading = "lazy";
      cover.className = "cover";
    } else {
      cover = document.createElement("span");
      cover.className = "cover blank";
      cover.textContent = venue.mark;
      cover.setAttribute("aria-hidden", "true");
    }
    const main = document.createElement("div");
    const link = document.createElement("a");
    link.href = `${root}${lang}j/${venue.id}/`;
    link.textContent = venue.label;
    const small = document.createElement("small");
    const code = document.createElement("code");
    code.textContent = `/plugin install ${venue.plugin}`;
    small.textContent = venue.full ? text.depth : text.breadth;
    const command = document.createElement("small");
    command.append(code);
    main.append(link, small, command);
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = text.copy;
    button.setAttribute("aria-label", `${text.copy} /plugin install ${venue.plugin}`);
    button.addEventListener("click", () => {
      if (button.textContent === text.copied) return;
      copy(button, `/plugin install ${venue.plugin}`, text.copied);
    });
    item.append(cover, main, button);
    return item;
  };

  const search = async () => {
    const query = clean(box.value);
    const kind = document.querySelector("input[name=kind]:checked").value;
    const url = new URL(location.href);
    if (query) url.searchParams.set("q", box.value.trim()); else url.searchParams.delete("q");
    history.replaceState(null, "", url);
    document.body.classList.toggle("searching", Boolean(query));
    results.hidden = !query;
    if (!query) return;
    const words = query.split(" ");
    const all = await load();
    if (clean(box.value) !== query) return;        // a later keystroke has taken over
    const scored = all.map((venue) => ({ venue, s: score(venue, query, words) }))
      .filter(({ venue, s }) => s && (!kind || venue.kind === kind));
    // Weak matches (discipline, mid-word) count only when no name matches.
    const named = scored.filter(({ s }) => s > 10);
    const found = (named.length ? named : scored)
      .sort((a, b) => b.s - a.s || b.venue.full - a.venue.full || b.venue.top - a.venue.top);
    hits.replaceChildren(...found.slice(0, shown).map(({ venue }) => row(venue)));
    count.textContent = found.length ? text.found.replace("{n}", found.length) : "";
    none.hidden = found.length > 0;
    document.getElementById("add").hidden = !found.length;
    more.hidden = found.length <= shown;
  };

  const fresh = () => { shown = STEP; search(); };
  box.addEventListener("focus", load, { once: true });
  box.addEventListener("input", fresh);
  more.addEventListener("click", () => { shown += STEP; search(); });
  document.querySelectorAll("input[name=kind]").forEach((input) => input.addEventListener("change", fresh));
  document.querySelectorAll("[data-try]").forEach((button) => button.addEventListener("click", () => {
    box.value = button.dataset.try;
    box.focus();
    fresh();
  }));
  box.form.addEventListener("submit", (event) => {
    event.preventDefault();
    hits.querySelector("a")?.click();
  });
  const asked = new URLSearchParams(location.search).get("q");
  if (asked) { box.value = asked; fresh(); }
})();
