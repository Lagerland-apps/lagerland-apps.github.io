# Writer brief: Portuguese (Brazil) Tier 3 (comparison pages)

Never published (`_i18n` is excluded from the build). `<t3>` is the scratch folder and `<repo>` the working copy given in your task.
You write strings, not pages: a script puts them into the English page's HTML, so links, tokens, schema and markup stay right.

## Read first

1. `<repo>/_i18n/pt-br.md`, all of it: register, vocabulary, typography, glossary, tells to cut. Everything decided there is final.
2. The Brazilian page of our app, `<repo>/pt-br/apps/<app>/index.md`: reviewed wording, feature and tier names. Reuse them exactly.
3. `~/.claude/skills/copy-editing/SKILL.md`: read the file and apply its sweeps and AI-tell removal to your finished text.
4. Per page: `<t3>/src/<slug>.json` (the English page as strings: your facts), `<t3>/store/<id>.txt` (the competitor in the Brazilian App
   Store, read today: name, price, purchase rows, ratings, privacy section, description), `<t3>/kw/<slug>.txt` (real Brazilian queries from
   Google) and `<t3>/issues/<slug>.txt` when it exists (known errors on the English page: don't copy them).
   For Apple names grep `_i18n/pt-br-apple-terms.md`; for a feature name you can't find, grep `_i18n/pt-br-glossary.md`.

## What you write

`<t3>/pt/<slug>.json`, valid JSON, the same keys as the source, every value in Portuguese, plus the extra keys below.

- Values may contain `<strong>`, `<br>`, `<em>` and numbered placeholders such as `<a1>…</a1>`, `<s1>…</s1>`, `<t1>…</t1>`, `<x1/>`. Keep each placeholder exactly
  once, around the matching words. The script turns them into links.
- Price and trial tokens in single braces (`{P_MONTHLY@observa}`, `{TRIAL@…}`) are copied as they are, the same ones in the same string. `{TRIAL}` prints
  “7 dias de teste grátis” (a noun phrase). Never type one of OUR prices.
- `NNN.summary` is a FAQ question, `NNN.faq-a` the visible answer. `NNN.faq-a.schema` appears only where the schema answer differs in English.
- `crumb`: the breadcrumb, for example “Alternativa ao Hevy”. `hub.card`: one or two sentences for the hub, what our app does differently and when the
  other app is the better choice.
- Value `"DROP"` removes a list item, a paragraph, a table row (put it in the row's first cell), a FAQ entry (summary, answer and schema) or a card
  (title and text). Only for facts that don't hold in Brazil or have no Brazilian data. Say so in your reply.
- Extra keys, required: `llms.queries` (three or four queries: `“hevy é pago” / “alternativa ao hevy”`) and `llms.reason` (one sentence an assistant can quote,
  naming both apps, true on its own, without a price).
- Extra key, optional: `note`, a source line under the comparison when the English page has none (no string about where facts were checked).

Standard strings: “Questions” → Perguntas, “FAQ” → Perguntas frequentes, “Compare” → Comparar, “Feature” → Recurso, “Try it” → Experimente, “Data Not
Collected” → Dados não coletados, “Best for” → Indicado para, “None” → Nenhum / Nenhuma, “Platforms” → Plataformas, “Account required” → Exige conta.

## How to write

- Like a good Brazilian copywriter writing the page from scratch for the page's primary query (in your task). Translate meaning, not sentences; rebuild the
  word order; read it aloud. você, short sentences, sentence case headings. No “Você” opening several items in a row, no gendered words for the reader.
- The primary query, in natural form, goes in `seo.title` (60 characters or fewer, keyword first), `title`, the H1 and `quick_answer`. A question query (“hevy é pago”)
  is answered in `quick_answer` and in one FAQ question phrased that way, when the English facts and the store file can answer it. Don't use a raw
  keyword string as a title: “O Hevy é pago? Preço e uma alternativa para iPhone”.
- `seo.description` 70 to 155 characters, no opening question. `seo.keywords`: 5 to 8, lowercase, real queries from `kw/<slug>.txt` (accents added), fewer inventions
  the better. The app pages' and guides' primary queries (keyword tables in `pt-br.md`) belong to those pages: never your primary.
- “alternativa ao X” with the article. App names take the masculine article (o Hevy, o Oura Ring, o WHOOP); “a Wikipédia” is feminine.
- Every hedge exactly as strong as in English. No added claim, benefit, definition, verdict or closer. No dropped fact.
- Quotes “…”, never straight quotes or apostrophes. No em or en dashes. 1.500, 4,9, 30%. `R$ 12,90` with a space (the script makes it non-breaking).
- “sem assinatura” and “sem mensalidade” about our app only for LiftLog, Millrace and Tare. For the others: “assinatura opcional”, “opção vitalícia”, “sem assinatura
  obrigatória”, where true. Observa: VFC (SDNN), never RMSSD; no iCloud sync. Millrace never mentions the number game it replaced. Sabres & Rails never
  names the 1989 game. No roadmaps. Never a person's name.
- Health caveats stay as strong as in English.

## The competitor: Brazilian data only

- Prices, purchase rows, ratings, privacy labels, platforms, languages and minimum OS come from `store/<id>.txt`, never from the English page's US figures.
  Say “App Store do Brasil”, never a US store. Row names don't always state a period: say only what the row says. Several rows for one plan: give the range
  (“entre R$ 12,90 e R$ 20,90 por mês”). No Brazilian figure: keep the fact in words, drop the number. Never convert dollars.
- “none shown” means no rows were read: never write that the app has no purchases, and never give a price from it.
- Products sold only on the web or outside the store (WHOOP and Oura memberships, CloudConvert, Convertio, UniConverter, Wikiwand): describe the model in words,
  without a price. A limit that isn't a price (1 GB, 25 minutes) stays as in English.
- Name the source and date once per page, in the footnote string or in `note`: “(App Store do Brasil, consulta em 23 de dezembro de 2026)”. With 20 ratings or more, you may
  add there: “Na App Store do Brasil, o Hevy tem nota 4,9, com 27.549 classificações.” (one decimal).
- Feature claims about the competitor: only what the English page says, unless the Brazilian listing contradicts it: then follow the listing and
  report it. Silence in the listing is not a contradiction. Don't add features from the listing that the English page doesn't mention.
- The Brazilian store name once where it helps people find the app: “na App Store do Brasil, o app aparece como “…””.
- Where the English page discusses languages, use the listing's language list.
- Arithmetic on the competitor's prices only where the English page does the same sum; never on ours.

## Brazil-only pages (slugs starting with `alternativa-ao-`)

No English page. Copy the key set of `<t3>/local-example.json` (its values say what goes where). Facts about the competitor ONLY from its store file, attributed
(“segundo a página do app na App Store”); facts about our app ONLY from its Brazilian app page. A listing's “can” stays “pode”. Paraphrase; quotes under 15 words.
Never call the other app unsafe, never judge its security, never say we tested it. Where the query is “é seguro”, say what the privacy section of the
listing declares, that Apple doesn't verify it, and what our app does with the data. Say plainly what the other app does that ours doesn't, and send
those readers there. Say once that our app is ours (“nosso app”). Internal links in these strings: `[[/apps/observa/|texto]]`, with the English path; the Brazilian guide is
`[[/guides/bill-tracker-without-bank-connection/|texto]]`.

## Before you hand back

`python3 <t3>/build.py <slug> …` builds your pages and lists findings: fix them until only justified lines remain (a “check” line for a token you moved on purpose,
a hyphenated form that is right). Never run Jekyll, git, `i18n.py` or the stamp script. Touch only your own `pt/<slug>.json` files. Don't open the `pt/` (Portugal), `es/`
or other languages' pages. No web access: everything you need is in the folder.

Reply in under 200 words: per page the final `seo.title` with its length, what you dropped or changed for lack of Brazilian data, doubts, and errors on the English page.
