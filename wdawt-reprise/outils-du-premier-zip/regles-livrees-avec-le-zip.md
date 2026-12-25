# Working rules

Front end of WDAWT (*What Drugs Are We Taking*), a site to share and track **food supplements**. The name is a joke: in the code, the word is always `supplement`, never `drug`.

The API lives in [WDAWT/back](https://github.com/WDAWT/back). Its `CLAUDE.md` says how we work, and it applies here too: who does what, branches, pull requests, code and documentation in English, answers to the maintainer in French, no secret in the repository. This file only adds what is specific to the front end.

## The design is decided

`design/` holds the mockups of every screen. Reproduce them, do not reinterpret them: a screenshot of the site and its mockup should look the same.

| You need | Open |
|---|---|
| what a screen does, its address, its API calls, its other states | `design/SPEC.md` |
| what it looks like | `design/screens/<name>.png` |
| its structure and its exact sizes | `design/html/<name>.html`, with `design/html/mockup.css` |
| a colour, a text size, a radius, the shadow | `design/theme.css` |
| a text, in French or in English | `design/locales/fr.json` and `en.json` |
| the data of the mockups, as the API sends it | `design/demo.json`, with `design/images` |

- Read `design/SPEC.md` in full before the first line of code. Before building a screen, open all its `.png` and `.html` files.
- Never guess a size or a colour from a picture: read it in `mockup.css`.
- The HTML and `mockup.css` are there to be read, not copied. Build the same result with shadcn/ui and Tailwind.
- `design/` is the reference: never change it to match the code. Prettier, ESLint and Tailwind ignore it.
- Add nothing that the mockups or the specification do not contain: no chart, no gradient, no extra animation, no other colour. When something is missing or contradictory, ask the maintainer.

## Checking a screen

A screen is finished only after this comparison, for each of its pictures: light and dark, computer and phone.

1. Start the site with the data of the mockups: `npm run demo`.
2. With Playwright, open the address given in the specification, in the same state, theme and language, at the size of the picture and with a device scale factor of 1. Save the screenshot in `.screens/`, which Git ignores.
3. Open both images and write down every difference: position, size, spacing, colour, weight, icon, text.
4. Fix them and compare again, until nothing is left on the list.
5. Put the screenshots in the pull request, and say what still differs and why.

## Starting the project

`init` creates a `front` folder, so run it outside the repository, then move its content next to this file:

```bash
npx shadcn@latest init -t vite -b base -p nova --no-monorepo -n front
```

Then, at the root of the repository:

```bash
npx skills add shadcn/ui --skill shadcn --agent claude-code --yes
npm install @fontsource-variable/figtree
npm install --save-dev @playwright/test
npx playwright install chromium
```

Replace the theme written by `init` with `design/theme.css`, as its first lines explain, and remove the font of the preset. Copy `design/locales` to `src/locales`.

## Stack

Vite, React, TypeScript in strict mode, Tailwind CSS 4 and shadcn/ui are the maintainer's choice. For the rest, start with this list and ask before adding to it: React Router, TanStack Query, openapi-typescript with openapi-fetch, React Hook Form with Zod, i18next with react-i18next, Lucide icons, MSW, Vitest with Testing Library, and Playwright. Use the latest stable versions.

## Code

- **Components.** Always start from a shadcn/ui component. Give it the sizes, radii and variants of the mockups once, in `src/components/ui`. Pages only arrange components.
- **Colours.** Only the tokens of `theme.css`, such as `bg-card` or `text-muted-foreground`. No hexadecimal value, no Tailwind palette such as `bg-indigo-600`, and no `dark:` colour: the tokens already change with the theme.
- **Texts.** None in the components: they all come from `src/locales`, where both files always have the same keys.
- **API.** Its types are generated, never written by hand. Data from the server only lives in TanStack Query.
- **Rules.** Doses in words, stock levels, dates and numbers are pure functions in `src/lib`, with unit tests that cover the tables of the specification.
- **Accessibility.** Everything works with the keyboard, the focus stays visible, every field has a label and every icon button a name.

`package.json` offers `dev`, `demo`, `build`, `lint`, `typecheck`, `test`, `test:e2e` and `api:types`. All of them stay green.

## Order of work

`design/SPEC.md`, section 9, cuts the work into lots. One lot is one pull request. At the start of a session, resume at the first unfinished lot.
