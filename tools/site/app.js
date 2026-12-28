// Search on the home page, copy buttons everywhere. No dependencies.
(() => {
  "use strict";

  // A button's changed label is not read out; this line is.
  const said = document.createElement("p");
  said.className = "hidden";
  said.setAttribute("role", "status");
  document.body.append(said);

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
    said.textContent = done;
    setTimeout(() => { button.textContent = label; said.textContent = ""; }, 1600);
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
  const failed = document.getElementById("failed");
  const elsewhere = document.getElementById("elsewhere");
  const text = JSON.parse(results.dataset.text);
  const { root, lang } = results.dataset;
  const STEP = 30;
  let venues = null;
  let shown = STEP;

  // Case, accents, width and punctuation aside; Chinese has no spaces, so 经济学(季刊) is 经济学季刊.
  const clean = (s) => s.toLowerCase().normalize("NFKD").replace(/\p{M}/gu, "").replace(/[《》]/g, "")
    .replace(/&/g, " and ").replace(/[^\p{L}\p{N}]+/gu, " ").replace(/(\p{Script=Han}) (?=\p{Script=Han})/gu, "$1")
    .trim().replace(/^the (?=.)/, "");

  // What may be typed after a name without being part of it: "NeurIPS 2026", "AAAI-26", 管理世界杂志.
  const trimmed = (query) => query.replace(/ ?(19|20)?\d\d$/, "").replace(/(期刊|杂志|编辑部)$/, "").trim();

  const load = () => {
    venues ??= fetch(`${root}static/venues.json`).then((r) => r.json()).then((rows) => rows.map(
      ([id, label, names, kind, full, top, plugin, cover, mark, field, initials]) =>
        ({ id, label, names: names.map(clean), kind, full, top, plugin, cover, mark, field: clean(field), initials })))
      .catch((error) => { venues = null; throw error; });      // the next search tries again
    return venues;
  };

  // Exact name or acronym first, then the start of a name, the start of a word; then the discipline, then mid-word.
  const score = (venue, query, words) => {
    const han = /\p{Script=Han}/u.test(query);
    const joined = query.replaceAll(" ", "");                  // T-PAMI is TPAMI
    let best = 0;
    for (const name of venue.names) {
      if (name === query || name.replaceAll(" ", "") === joined) return 100;
      if (name.startsWith(query)) best = Math.max(best, 80);
      else if (` ${name}`.includes(` ${query}`)) best = Math.max(best, 60);
      else if (han && name.includes(query)) best = Math.max(best, 40);
      else if (words.length > 1 && words.every((w) => ` ${name}`.includes(` ${w}`))) best = Math.max(best, 30);
    }
    if (venue.initials === joined) best = Math.max(best, 70);  // a guess at an acronym, so below a real one
    if (best) return best;
    const start = ` ${venue.field}`.includes(` ${query}`);
    if (start || (han && venue.field.includes(query))) return 10;
    return query.length > 2 && venue.names.some((name) => name.includes(query)) ? 5 : 0;
  };

  const find = (all, query) => {
    const words = query.split(" ");
    const scored = query ? all.map((venue) => ({ venue, s: score(venue, query, words) })).filter(({ s }) => s) : [];
    // Weak matches (discipline, mid-word) count only when no name matches.
    const named = scored.filter(({ s }) => s > 10);
    if (!scored.length && trimmed(query) !== query) return find(all, trimmed(query));
    return (named.length ? named : scored)
      .sort((a, b) => b.s - a.s || Boolean(b.venue.full) - Boolean(a.venue.full) || b.venue.top - a.venue.top);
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
    small.textContent = [text.breadth, text.depth, text.both][venue.full];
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
    const kind = document.querySelector("input[name=kind]:checked");
    const url = new URL(location.href);
    if (query) url.searchParams.set("q", box.value.trim()); else url.searchParams.delete("q");
    history.replaceState(null, "", url);
    document.body.classList.toggle("searching", Boolean(query));
    results.hidden = !query;
    if (!query) {
      hits.replaceChildren();                    // Enter opens the first hit
      return;
    }
    let all;
    try {
      all = await load();
    } catch {
      hits.replaceChildren();
      count.textContent = "";
      for (const part of [none, elsewhere, more, document.getElementById("add")]) part.hidden = true;
      failed.hidden = false;
      return;
    }
    if (clean(box.value) !== query) return;        // a later keystroke has taken over
    const found = find(kind.value ? all.filter((venue) => venue.kind === kind.value) : all, query);
    const everywhere = found.length ? found : find(all, query);
    hits.replaceChildren(...found.slice(0, shown).map(({ venue }) => row(venue)));
    failed.hidden = true;
    none.hidden = everywhere.length > 0;
    elsewhere.hidden = found.length > 0 || !everywhere.length;
    const other = text.elsewhere.replace("{k}", kind.dataset.name).replace("{n}", everywhere.length);
    elsewhere.firstElementChild.textContent = other;
    count.textContent = found.length ? text.found.replace("{n}", found.length) : everywhere.length ? other : text.none;
    count.className = found.length ? "" : "hidden";      // shown in full below; here it is read out
    document.getElementById("add").hidden = !found.length;
    more.hidden = found.length <= shown;
  };

  const fresh = () => { shown = STEP; search(); };
  box.addEventListener("focus", () => load().catch(() => {}), { once: true });
  box.addEventListener("input", fresh);
  more.addEventListener("click", () => { shown += STEP; search(); });
  document.querySelectorAll("input[name=kind]").forEach((input) => input.addEventListener("change", fresh));
  elsewhere.querySelector("button").addEventListener("click", () => {
    document.querySelector("input[name=kind][value='']").checked = true;
    fresh();
  });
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
