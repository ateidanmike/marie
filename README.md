# Mary Nasimiyu Portfolio

A playful one-page portfolio for Mary Nasimiyu, creative designer and social media strategist in Nairobi.

Plain HTML, CSS and JavaScript with no build step. Open `index.html` or serve the folder with any static host, such as GitHub Pages, Netlify or Vercel.

## What's inside

- `index.html` is the whole site: work grid with project slideshows, "Flick through the feed" card stack, Strategy vs Design dial, about, experience, poster playground and a WhatsApp contact note.
- `img/` holds Mary's photos and logos, and `img/work/` holds the social posts and flyers.
- `og-image.jpg` is the share image, and `favicon.*`, `apple-touch-icon.png`, `icon-*.png` and `site.webmanifest` are the icons.

## Before going live

- Hosted on Vercel at https://www.marynasimiyu.co.ke. The canonical, `og:url`, `og:image` and `twitter:image` tags point there, so update them if the domain changes.
- Replace the Wakanet Farming posts: they still say "Lorem ipsum" in the contact bar.
- Swap the screenshot crops in `img/work/` for full-size exports where possible.

## Shareable pages

- `/work/`, `/about/` and `/case-studies/jishikie-254/` show only that section, plus contact. Each has its own title and link preview.
- They are generated from `index.html`. After any change to `index.html`, run `python3 scripts/build_pages.py` and commit the result.
- `sitemap.xml` lists every page for Google. Add new pages there and update `lastmod`. `robots.txt` points to it.
- The "Copy link" buttons copy the https://www.marynasimiyu.co.ke/ address of each page.

## CV

- `Mary-Nasimiyu-CV.pdf` is the downloadable CV, linked from the header, nav, About and contact sections.
- Edit `cv/cv.html`, then rebuild the PDF with headless Chrome:
  `google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=Mary-Nasimiyu-CV.pdf cv/cv.html`
