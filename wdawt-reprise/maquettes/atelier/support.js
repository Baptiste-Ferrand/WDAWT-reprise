// Petit moteur local, seulement pour voir mes écrans avant de les publier.
// Il imite ce que le canevas sait faire : {{valeurs}}, sc-if, sc-for, dc-import, évènements.
(() => {
  const fichiers = {};
  const camel = (s) => s.replace(/-([a-z])/g, (_, c) => c.toUpperCase());

  window.DCLogic = class {
    constructor(props) { this.props = props; this.state = {}; }
    setState(change) {
      const suite = typeof change === "function" ? change(this.state, this.props) : change;
      this.state = { ...this.state, ...suite };
      window.__rendre();
    }
    forceUpdate() { window.__rendre(); }
    renderVals() { return {}; }
  };

  async function charger(nom) {
    if (fichiers[nom]) return;
    const texte = (await (await fetch(`./${nom}.dc.html`)).text()).replace(/<(\/?)(table|thead|tbody|tfoot|tr|td|th|select|option)\b/g, "<$1z-$2");
    const doc = new DOMParser().parseFromString(texte, "text/html");
    const racine = doc.querySelector("x-dc");
    const helmet = racine.querySelector("helmet");
    if (helmet) { [...helmet.children].forEach((n) => document.head.append(n.cloneNode(true))); helmet.remove(); }
    const code = doc.querySelector("script[data-dc-script]").textContent;
    fichiers[nom] = { noeuds: [...racine.childNodes], Classe: new Function("DCLogic", `${code}; return Component;`)(window.DCLogic) };
    const enfants = [];
    (function chercher(liste) { liste.forEach((n) => { if (n.nodeName === "DC-IMPORT") enfants.push(n.getAttribute("name")); chercher([...(n.childNodes || [])]); }); })(fichiers[nom].noeuds);
    for (const e of enfants) await charger(e);
  }

  const lire = (chemin, portee) => {
    const c = chemin.trim();
    if (c === "true") return true;
    if (c === "false") return false;
    if (c === "null") return null;
    if (/^-?\d+(\.\d+)?$/.test(c)) return Number(c);
    return c.split(".").reduce((v, k) => (v == null ? undefined : v[k]), portee);
  };
  const valeur = (texte, portee) => {
    const seul = texte.match(/^\s*\{\{([^}]+)\}\}\s*$/);
    if (seul) return lire(seul[1], portee);
    return texte.replace(/\{\{([^}]+)\}\}/g, (_, c) => { const v = lire(c, portee); return v == null ? "" : v; });
  };

  const instances = {};
  let passage = 0; // un composant absent d'un rendu est démonté, comme dans React
  function composant(nom, props, cle) {
    let i = instances[cle];
    if (!i || i.nom !== nom) {
      i = instances[cle] = { nom, objet: new fichiers[nom].Classe(props), neuf: true };
    }
    i.objet.props = props; i.passage = passage;
    const sortie = rendre(fichiers[nom].noeuds, i.objet.renderVals() || {}, cle);
    if (i.neuf) { i.neuf = false; i.objet.componentDidMount && setTimeout(() => i.objet.componentDidMount()); }
    return sortie;
  }

  function rendre(noeuds, portee, cle) {
    const sortie = [];
    noeuds.forEach((n, rang) => {
      const c = `${cle}/${rang}`;
      if (n.nodeType === 3) { sortie.push(document.createTextNode(n.data.replace(/\{\{([^}]+)\}\}/g, (_, c) => { const v = lire(c, portee); return v == null || v === false ? "" : v; }))); return; }
      if (n.nodeType !== 1) return;
      const nom = n.nodeName;
      if (nom === "SC-IF") { if (valeur(n.getAttribute("value"), portee)) sortie.push(...rendre([...n.childNodes], portee, c)); return; }
      if (nom === "SC-FOR") {
        (valeur(n.getAttribute("list"), portee) || []).forEach((item, k) =>
          sortie.push(...rendre([...n.childNodes], { ...portee, [n.getAttribute("as")]: item, $index: k }, `${c}.${k}`)));
        return;
      }
      if (nom === "DC-IMPORT") {
        const props = {};
        [...n.attributes].forEach((a) => { if (!["name"].includes(a.name) && !a.name.startsWith("hint-")) props[camel(a.name)] = valeur(a.value, portee); });
        sortie.push(...composant(n.getAttribute("name"), props, c));
        return;
      }
      const e = document.createElementNS(n.namespaceURI, n.localName.replace(/^z-/, ''));
      [...n.attributes].forEach((a) => {
        const v = valeur(a.value, portee);
        if (a.name.startsWith("on")) { if (typeof v === "function") e.addEventListener(a.name === "onchange" && ["INPUT", "TEXTAREA"].includes(nom.replace("Z-", "")) ? "input" : a.name.slice(2), v); return; }
        if (v === undefined || v === null || v === false) return;
        if (a.name === "value" && nom === "TEXTAREA") { e.textContent = v; return; }
        e.setAttribute(a.name, v === true ? "" : v);
      });
      e.append(...rendre([...n.childNodes], portee, c));
      if (nom === "Z-SELECT" && n.hasAttribute("value")) e.value = valeur(n.getAttribute("value"), portee);
      sortie.push(e);
    });
    return sortie;
  }

  document.addEventListener("DOMContentLoaded", async () => {
    const nom = decodeURIComponent(location.pathname.split("/").pop().replace(".dc.html", ""));
    await charger(nom);
    const props = Object.fromEntries([...new URLSearchParams(location.search)].map(([k, v]) => [k, v === "true" ? true : v === "false" ? false : v]));
    const hote = document.createElement("div");
    window.__rendre = () => {
      passage += 1;
      hote.replaceChildren(...composant(nom, props, nom));
      for (const c in instances) if (instances[c].passage !== passage) delete instances[c];
    };
    document.querySelector("x-dc").replaceWith(hote);
    window.__rendre();
    await document.fonts.ready;
    document.body.dataset.pret = "oui";
  });
})();
