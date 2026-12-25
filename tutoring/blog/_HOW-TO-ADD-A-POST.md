# How to add a blog post

(Files whose names start with `_` are not published by GitHub Pages, so this note stays private.)

1. **Copy the sample post folder**
   - English: copy `tutoring/blog/eigenvalues-eigenvectors-3x3/` → `tutoring/blog/your-new-slug/`
   - Russian: copy `ru/tutoring/blog/eigenvalues-eigenvectors-3x3/` → `ru/tutoring/blog/your-new-slug/`
   - Slug: short, lowercase, hyphens, matching what people search, e.g. `integration-by-parts-examples`.

2. **Edit the new `index.html`** (search the file for the old slug and replace every match):
   - `<title>` and `<meta name="description">`: the exact phrase people search, under ~60 and ~155 characters.
   - `canonical`, both `hreflang` links, `og:url`, and the JSON-LD `mainEntityOfPage` / dates.
   - The EN/RU switch link in the header.
   - `<h1>`, the tag (subject) and date line.
   - The `<article>`: write your content. Math: `\( ... \)` inline, `$$ ... $$` on its own line.
   - The call-to-action box and "More to explore" links (point them to the right subject).

3. **List it on the blog page**: in `tutoring/blog/index.html` (and `ru/tutoring/blog/index.html`), copy one
   `<a class="post">` block, put it at the top of `<div class="posts">`, and change the link,
   `data-tag`, date, title and summary.
   `data-tag` must be one of: `calculus`, `linear-algebra`, `discrete-math`,
   `differential-equations`, `probability-statistics`.

4. **Sitemap**: nothing to do. After you push to `main`, the "Update sitemap" GitHub Action
   rebuilds `sitemap.xml` and commits it. (To do it by hand: `python3 _make-sitemap.py`.)

5. **Ask search engines to crawl it**: Google Search Console → URL inspection → Request indexing;
   Yandex Webmaster → Индексирование → Переобход страниц.

Boxes you can use inside `<article>`:

```html
<div class="box"><strong>Tip title</strong>Text…</div>          <!-- red highlight -->
<div class="box grey"><strong>Note</strong>Text…</div>          <!-- grey note -->
<details><summary>Show answer</summary><p>Answer…</p></details> <!-- hidden answer -->
```
