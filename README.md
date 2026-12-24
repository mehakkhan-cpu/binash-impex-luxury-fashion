# BINASH IMPEX - Haute Couture & Ready-to-Wear

A static, multi-page luxury fashion experience.

## Pages

- `index.html` - Maison homepage
- `collections.html` - Archival collections
- `about.html` - Heritage and craftsmanship
- `contact.html` - Private concierge and correspondence
- `bespoke.html` - Private client salon and travelling tailor booking
- `product-coat.html` - Archival cashmere coat showcase
- `atelier.html` - Atelier craftsmanship story
- `flagship.html` - Ready-to-wear flagship
- `404.html` - Not-found page

## Local preview

Python 3 is the only runtime required. From the project directory, run:

```powershell
python preview.py
```

The server binds to `127.0.0.1`, tries ports `3000`, `5000`, `5500`, `8000`,
`8081`, `8888`, and `9000` in order, then asks the operating system for an
available port. It prints the exact URL and opens it in the default browser.
If automatic browser opening is unavailable, open the printed URL manually.

To select a specific port:

```powershell
python preview.py --port 3000
```

Use `--port 0` to request an operating-system-assigned port, or
`--no-browser` to start the server without opening a browser. Stop the server
with Ctrl+C. This preview server does not provide live reload.

The pages are static, but Google Fonts and some contact form integrations need
an internet connection.

## Web3Forms contact form

The contact form sends submissions to the Vercel serverless endpoint at
`/api/contact`, which forwards them to Web3Forms. Set the Vercel environment
variable `WEB3FORMS_ACCESS_KEY` to the access key from Web3Forms, then redeploy.
This project is plain HTML and does not use Vite or Next.js, so no frontend
environment-variable prefix is applicable. The key stays on the server and is
not exposed in the page source.

The local Python preview server serves static files only; the contact endpoint
is available when deployed on Vercel (or when running Vercel's local development
server).

## Deployment

The static pages can be hosted on GitHub Pages, Vercel, Netlify, Firebase
Hosting, or Cloudflare Pages.
