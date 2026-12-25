  // ---- Shared by the components: the data of the mockups, then the rules of the nutrition. ----
  base() {
    /*DONNEES*/
    const by = (list) => Object.fromEntries(list.map((x) => [x.id, x]));
    return {
      foods: by(foods.map(([id, fr, en, kcal, carb, prot, fib, fat, mine]) => ({ id, fr, en, kcal, carb, prot, fib, fat, mine: !!mine }))),
      meals: by(meals.map(([id, owner, name, foods, supps, text]) => ({ id, owner, name, foods, supps, text }))),
      days: by(days.map(([id, owner, name, meals, text]) => ({ id, owner, name, meals, text }))),
    };
  }
  library() {
    // The fields of GET /users/{id}/supplements, plus the purchases of GET /supplements/{id}/restocks.
    const whey = { kcal: 113, carb: 1.5, prot: 24, fib: 0, fat: 1.2 };
    return {
      magnesium: { name: 'Magnésium bisglycinate', strength: '100 mg de magnésium par gélule', unit: 'capsule', amount: 2, intakes: 1, days: 7, timing: 'Au coucher', img: '@@produit-magnesium@@', shop: 'boutique.example', code: 'CAMILLE10', restocks: [['2026-12-03', 60], ['2026-11-04', 90]], description: 'Bisglycinate, plus doux pour le ventre que l\u2019oxyde. Je le prends depuis novembre.' },
      d3: { name: 'Vitamine D3', strength: '500 UI par goutte', unit: 'drop', amount: 2, intakes: 1, days: 7, timing: 'Au petit-déjeuner', img: '@@produit-vitamine-d3@@', shop: 'boutique.example', code: 'CAMILLE10', restocks: [['2026-07-02', 360]], description: 'Flacon compte-gouttes, dans de l\u2019huile d\u2019olive. Une goutte dans le café, ça ne se sent pas.' },
      creatine: { name: 'Créatine monohydrate', strength: 'Poudre micronisée, sans arôme', unit: 'gram', amount: 5, intakes: 1, days: 7, timing: 'Après l\u2019entraînement', img: '@@produit-creatine@@', shop: 'boutique.example', code: 'CAMILLE10', restocks: [['2026-11-15', 500], ['2026-09-10', 300]], description: 'Se dissout bien dans un grand verre d\u2019eau tiède. Une cuillère rase fait 5 g.' },
      omega: { name: 'Oméga-3', strength: '500 mg d\u2019EPA et DHA par gélule', unit: 'capsule', amount: 1, intakes: 2, days: 7, timing: 'Midi et soir, pendant le repas', img: '@@produit-omega-3@@', shop: 'boutique.example', code: 'CAMILLE10', restocks: [['2026-11-21', 60]], description: 'Gélules moyennes, sans goût de poisson. À garder au frais.' },
      whey: { name: 'Whey native vanille', strength: '24 g de protéines par dose', unit: 'scoop', amount: 1, intakes: 1, days: 4, timing: 'Après l\u2019entraînement', img: '@@produit-whey@@', shop: 'boutique.example', code: 'CAMILLE10', restocks: [['2026-12-10', 28]], description: 'Peu sucrée. Mieux au shaker qu\u2019à la cuillère.', nut: whey },
      electrolytes: { name: 'Électrolytes', unit: 'sachet', amount: 1, intakes: 1, days: 3, timing: 'Pendant le sport', restocks: [], description: 'Seulement les jours de course longue.' },
      zinc: { name: 'Zinc', strength: '10 mg par comprimé', unit: 'tablet', amount: 1, intakes: 1, days: 7, timing: 'Le matin', img: '@@produit-zinc@@', shop: 'boutique.example', restocks: [['2026-11-30', 90]], description: 'Petit comprimé, facile à avaler.' },
      wheyTheo: { name: 'Whey native chocolat', strength: '24 g de protéines par dose', unit: 'scoop', amount: 1, intakes: 2, days: 5, timing: 'Au réveil et après l\u2019entraînement', img: '@@produit-whey@@', shop: 'boutique.example', code: 'THEO15', description: 'Le meilleur chocolat que j\u2019ai goûté. Deux doses les jours d\u2019entraînement, rien le week-end.', nut: whey },
      spiruline: { name: 'Spiruline', strength: '500 mg par comprimé', unit: 'tablet', amount: 6, intakes: 1, days: 7, timing: 'Au petit-déjeuner', img: '@@produit-spiruline@@', shop: 'boutique.example', code: 'THEO15', description: 'Produite en Bretagne. Le goût est fort, d\u2019où les comprimés.' },
      vitamineC: { name: 'Vitamine C', strength: '500 mg par comprimé', unit: 'tablet', amount: 1, intakes: 1, days: 7, timing: 'Le matin', img: '@@produit-vitamine-c@@', shop: 'boutique.example', code: 'THEO15', description: 'Effervescente, goût orange.' },
      collagene: { name: 'Collagène marin', strength: '10 g par sachet', unit: 'sachet', amount: 1, intakes: 1, days: 7, timing: 'Dans le café', img: '@@produit-collagene@@', shop: 'boutique.example', code: 'THEO15', description: 'Sans goût, se mélange à tout.', nut: { kcal: 36, carb: 0, prot: 9, fib: 0, fat: 0 } },
      probiotiques: { name: 'Probiotiques', strength: '10 milliards d\u2019UFC par gélule', unit: 'capsule', amount: 1, intakes: 1, days: 7, timing: 'À jeun', img: '@@produit-probiotiques@@', shop: 'boutique.example', description: 'Cure d\u2019un mois, deux fois par an.' },
    };
  }
  // Everything that exists, with what the visitor of the prototype has changed. `null` is something deleted.
  world(data) {
    const base = this.base(), library = this.library(), k = data ?? {}, eat = k.eat ?? {};
    const supps = {};
    for (const [id, x] of [...Object.entries(library), ...(k.added ?? []).map((x) => [x.id, x])]) if (!(k.gone ?? {})[id]) supps[id] = { ...x, ...(k.edits ?? {})[id], id };
    const kept = (all) => Object.fromEntries(Object.entries(all).filter(([, x]) => x));
    return { supps, foods: kept({ ...base.foods, ...eat.foods }), meals: kept({ ...base.meals, ...eat.meals }), days: kept({ ...base.days, ...eat.days }), order: eat.order };
  }
  daysOf(w, who) {
    const list = Object.values(w.days).filter((d) => d.owner === who);
    const rank = (d) => (w.order && w.order.includes(d.id) ? w.order.indexOf(d.id) : 99);
    return who === 'camille' ? list.sort((a, b) => rank(a) - rank(b)) : list;
  }
  say(x, fr, digits = 1) { return x.toLocaleString(fr ? 'fr-FR' : 'en-US', { maximumFractionDigits: digits }); }
  round(x, digits = 0) { const p = 10 ** digits; return Math.round(x * p + 1e-7) / p; }
  kcal(x, fr) { return `${this.say(this.round(x), fr, 0)}\u00a0kcal`; }
  // No decimal from 10 up and one below, like what is left of a supplement.
  grams(x, fr, partial) { return `${partial ? '\u2265\u00a0' : ''}${this.say(this.round(x, x >= 10 ? 0 : 1), fr)}\u00a0g`; }
  exact(x, fr) { return x == null ? '\u2013' : `${this.say(this.round(x, 1), fr)}\u00a0g`; }
  time(t, fr) {
    if (fr) return t;
    const [h, m] = t.split(':').map(Number);
    return `${h % 12 || 12}:${String(m).padStart(2, '0')}\u00a0${h < 12 ? 'AM' : 'PM'}`;
  }
  amount(n, unit, fr) {
    const u = { capsule: ['gélule', 'gélules', 'capsule', 'capsules'], tablet: ['comprimé', 'comprimés', 'tablet', 'tablets'], gram: ['g', 'g', 'g', 'g'], milliliter: ['ml', 'ml', 'ml', 'ml'], scoop: ['dose', 'doses', 'scoop', 'scoops'], drop: ['goutte', 'gouttes', 'drop', 'drops'], sachet: ['sachet', 'sachets', 'sachet', 'sachets'] }[unit];
    return `${this.say(n, fr, 3)}\u00a0${u[fr ? (n >= 2 ? 1 : 0) : n === 1 ? 2 : 3]}`;
  }
  // A supplement counts for one unit, or for 100 g or 100 ml. So does a food.
  times(v, q) { return { kcal: v.kcal * q, carb: v.carb * q, prot: v.prot * q, fib: v.fib == null ? null : v.fib * q, fat: v.fat * q }; }
  sum(list) {
    const t = { kcal: 0, carb: 0, prot: 0, fib: 0, fat: 0, partial: false };
    for (const v of list) { for (const k of ['kcal', 'carb', 'prot', 'fat']) t[k] += v[k]; t.fib += v.fib ?? 0; t.partial = t.partial || v.fib == null || !!v.partial; }
    return t;
  }
  figures(t, fr) {
    const share = [['c', 4 * t.carb], ['p', 4 * t.prot], ['f', 9 * t.fat]].filter(([, n]) => n > 0);
    return {
      kcal: this.kcal(t.kcal, fr), none: !(t.kcal > 0), some: t.kcal > 0,
      split: share.length ? share.map(([className, n]) => ({ className, grow: this.round(n, 1) })) : [{ className: 'none', grow: 1 }],
      macros: [
        { className: 'key c', label: fr ? 'Glucides' : 'Carbs', value: this.grams(t.carb, fr) }, { className: 'key p', label: fr ? 'Protéines' : 'Protein', value: this.grams(t.prot, fr) },
        { className: 'key fi', label: fr ? 'Fibres' : 'Fibre', value: this.grams(t.fib, fr, t.partial) }, { className: 'key f', label: fr ? 'Lipides' : 'Fat', value: this.grams(t.fat, fr) },
      ],
      cells: t.kcal > 0 ? { kcal: this.say(this.round(t.kcal), fr, 0), carb: this.exact(t.carb, fr), prot: this.exact(t.prot, fr), fib: `${t.partial ? '\u2265\u00a0' : ''}${this.exact(t.fib, fr)}`, fat: this.exact(t.fat, fr) } : {},
    };
  }
  shortNames(names) { return names.map((n) => n.split(/[,(]/)[0].trim()).map((n, i) => (i ? n.slice(0, 1).toLowerCase() + n.slice(1) : n)).join(', '); }
  mealView(meal, w, fr) {
    const foods = meal.foods.filter(([id]) => w.foods[id]).map(([id, q]) => {
      const f = w.foods[id], v = this.times(f, q / 100);
      return { id, name: fr ? f.fr : f.en ?? f.fr, mine: f.mine, q: `${this.say(q, fr, 3)}\u00a0${f.unit === 'milliliter' ? 'ml' : 'g'}`, v, kcal: this.say(this.round(v.kcal), fr, 0), carb: this.exact(v.carb, fr), prot: this.exact(v.prot, fr), fib: this.exact(v.fib, fr), fat: this.exact(v.fat, fr) };
    });
    const takes = meal.supps.filter(([id]) => w.supps[id]).map(([id, q]) => {
      const s = w.supps[id], v = s.nut ? this.times(s.nut, s.unit === 'gram' || s.unit === 'milliliter' ? q / 100 : q) : null;
      return { id, name: s.name, img: s.img, noImg: !s.img, q: this.amount(q, s.unit, fr), v, ...(v ? { kcal: this.say(this.round(v.kcal), fr, 0), carb: this.exact(v.carb, fr), prot: this.exact(v.prot, fr), fib: this.exact(v.fib, fr), fat: this.exact(v.fat, fr) } : {}) };
    });
    const total = this.sum([...foods, ...takes].map((x) => x.v).filter(Boolean));
    const weight = meal.foods.filter(([id]) => w.foods[id]).reduce((n, [, q]) => n + q, 0);
    return {
      ...meal, foods, takes, total, ...this.figures(total, fr), hasFoods: foods.length > 0, onlyTakes: foods.length === 0, hasTakes: takes.length > 0,
      weight: weight ? (fr ? `${this.say(weight, fr)}\u00a0g d\'aliments` : `${this.say(weight, fr)}\u00a0g of food`) : fr ? 'compléments' : 'supplements',
      sub: foods.length ? this.shortNames(foods.map((f) => f.name)) : fr ? 'Seulement des compléments' : 'Supplements only', takeNames: takes.map((t) => t.name).join(', '), official: foods.some((f) => !f.mine),
    };
  }
  hours(times) {
    const count = Array(24).fill(0);
    for (const t of times) count[Number(t.split(':')[0])] += 1;
    return count.map((n) => ({ className: n ? 'cap' : 'cap off', parts: Array(Math.min(Math.max(n, 1), 4)).fill(0) }));
  }
  dayView(day, w, fr) {
    const slots = day.meals.filter(([, id]) => w.meals[id]).sort((a, b) => (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0)).map(([at, id]) => ({ at, time: this.time(at, fr), ...this.mealView(w.meals[id], w, fr) }));
    const n = slots.length, first = slots[0], last = slots.at(-1);
    const total = this.sum(slots.map((s) => s.total));
    const takes = Object.values(Object.fromEntries(slots.flatMap((s) => s.takes).map((x) => [x.id, x])));
    const count = fr ? `${n} repas` : `${n} meal${n === 1 ? '' : 's'}`;
    return {
      ...day, slots, total, ...this.figures(total, fr), hours: this.hours(slots.map((s) => s.at)), takes: takes.slice(0, 10), takeNames: takes.map((x) => x.name).join(', '), hasTakes: takes.length > 0, top: slots.slice(0, 6), more: n > 6 ? (fr ? `et ${n - 6} autre${n > 7 ? 's' : ''}` : `and ${n - 6} more`) : '',
      sub: n === 0 ? (fr ? 'Aucun repas' : 'No meals') : n === 1 ? `${count}, ${fr ? 'à' : 'at'} ${first.time}` : fr ? `${count}, de ${first.time} à ${last.time}` : `${count}, ${first.time} to ${last.time}`,
    };
  }
  // The rule of src/domain/model/stock.py, with one dose: a day takes a seventh of what a week takes.
  estimate(item) {
    const bought = [...(item.restocks ?? [])].sort((a, b) => (a[0] < b[0] ? -1 : 1));
    if (!bought.length) return {};
    const dayOf = (iso) => Math.round(Date.parse(`${iso}T00:00Z`) / 864e5);
    const weekly = item.amount * item.intakes * item.days, today = dayOf('2026-12-24');
    let sevenths = 0, day = dayOf(bought[0][0]);
    for (const [when, n] of bought) {
      sevenths = Math.max(sevenths - (dayOf(when) - day) * weekly, 0) + n * 7;
      day = dayOf(when);
    }
    const end = day + Math.floor(sevenths / weekly);
    return { stock: Math.round(Math.max(sevenths - (today - day) * weekly, 0) / 7), left: end - today, out: new Date(end * 864e5).toISOString().slice(0, 10) };
  }
  people() {
    return {
      alice: ['Alice', '@@avatar-alice@@', '', ['d3', 'probiotiques', 'collagene']], camille: ['Camille', '@@avatar-camille@@', '@@couverture-collines@@', ['magnesium', 'd3', 'creatine', 'omega', 'whey', 'electrolytes', 'zinc']],
      emma: ['Emma', '', '', ['d3', 'magnesium']], hugo: ['Hugo', '@@avatar-hugo@@', '@@couverture-mer@@', ['creatine', 'whey', 'electrolytes', 'omega']],
      ines: ['Inès', '@@avatar-ines@@', '@@couverture-collines@@', ['magnesium', 'd3', 'zinc', 'spiruline']], jules: ['Jules', '', '', ['creatine', 'whey', 'zinc']],
      maxime: ['Maxime', '@@avatar-maxime@@', '', ['wheyTheo', 'creatine']], nadia: ['Nadia', '@@avatar-nadia@@', '@@couverture-collines@@', ['vitamineC', 'zinc', 'omega', 'collagene', 'd3']],
      paul: ['Paul', '', '', ['vitamineC']], sarah: ['Sarah', '@@avatar-sarah@@', '@@couverture-mer@@', ['electrolytes', 'magnesium', 'spiruline']],
      theo: ['Théo', '@@avatar-theo@@', '@@couverture-mer@@', ['creatine', 'wheyTheo', 'spiruline', 'vitamineC', 'collagene', 'probiotiques', 'magnesium']], yanis: ['Yanis', '', '', ['whey', 'omega', 'electrolytes']],
    };
  }
  // The supplements that someone still has.
  suppsOf(data, who) {
    const k = data ?? {}, ids = this.people()[who][3];
    return who === 'camille' ? [...ids, ...(k.added ?? []).map((x) => x.id)].filter((id) => !(k.gone ?? {})[id]) : ids;
  }
