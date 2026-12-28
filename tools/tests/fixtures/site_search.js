// Runs static/app.js of a built site against a small stand-in for the DOM and prints, as JSON,
// what a visitor sees after each step. Used by test_site.py:
//   node site_search.js <site> '[["type", "qje"], ["kind", "china"], ["offline"], ["online"], ["enter"], ["all"]]'
"use strict";
const fs = require("fs");
const vm = require("vm");
const [site, steps] = [process.argv[2], JSON.parse(process.argv[3])];

const opened = [];
const element = (tag) => ({
  tag, hidden: false, children: [], dataset: {}, listeners: {}, textContent: "", value: "", className: "",
  classList: { toggle() {} },
  get firstElementChild() { return this.children[0]; },
  addEventListener(type, f) { (this.listeners[type] ??= []).push(f); },
  append(...nodes) { this.children.push(...nodes); },
  replaceChildren(...nodes) { this.children = nodes; },
  setAttribute() {}, focus() {},
  querySelector(name) {
    for (const child of this.children) {
      const found = child.tag === name ? child : child.querySelector(name);
      if (found) return found;
    }
    return null;
  },
  click() { if (this.href) opened.push(this.href); this.fire("click"); },
  fire(type) { for (const f of this.listeners[type] ?? []) f({ preventDefault() {} }); },
});

const page = fs.readFileSync(`${site}/index.html`, "utf8");
const ids = Object.fromEntries(["q", "results", "hits", "count", "none", "more", "add", "failed", "elsewhere"]
  .map((id) => [id, element("div")]));
const text = page.match(/data-text="([^"]*)"/)[1].replaceAll("&quot;", '"');
ids.results.dataset = { root: "", lang: "", text };
ids.elsewhere.append(element("p"), element("button"));
ids.q.form = element("form");
const kinds = [...page.matchAll(/name="kind" value="(\w*)" data-name="([^"]*)"/g)].map(([, value, name]) =>
  Object.assign(element("input"), { value, dataset: { name } }));
let kind = kinds[0];
Object.defineProperty(kinds[0], "checked", { set() { kind = kinds[0]; } });

globalThis.document = {
  body: element("body"),
  getElementById: (id) => ids[id],
  querySelectorAll: (selector) => (selector === "input[name=kind]" ? kinds : []),
  querySelector: (selector) => (selector.includes(":checked") ? kind : kinds[0]),
  createElement: element,
};
globalThis.location = { href: "https://example.org/", search: "" };
globalThis.history = { replaceState() {} };
let online = true;
globalThis.fetch = async () => {
  if (!online) throw new Error("offline");
  return { json: async () => JSON.parse(fs.readFileSync(`${site}/static/venues.json`, "utf8")) };
};

vm.runInThisContext(fs.readFileSync(`${site}/static/app.js`, "utf8"), { filename: "app.js" });
(async () => {
  const seen = [];
  for (const [step, value] of steps) {
    if (step === "type") { ids.q.value = value; ids.q.fire("input"); }
    if (step === "kind") { kind = kinds.find((k) => k.value === value); kind.fire("change"); }
    if (step === "offline" || step === "online") online = step === "online";
    if (step === "enter") ids.q.form.fire("submit");
    if (step === "all") ids.elsewhere.querySelector("button").click();
    await new Promise((resolve) => setTimeout(resolve, 20));
    seen.push({
      hits: ids.hits.children.map((item) => item.querySelector("a").href.split("/").at(-2)),
      count: ids.count.textContent, none: !ids.none.hidden, failed: !ids.failed.hidden,
      elsewhere: !ids.elsewhere.hidden, opened: opened.length,
    });
  }
  console.log(JSON.stringify(seen));
})();
