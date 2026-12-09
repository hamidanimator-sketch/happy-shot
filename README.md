# HAPPY SHOT

Premium marketing site for **Happy Shot** — a naturally fermented sparkling botanical drink.
React + Vite front end with a small Express API for contact and distribution inquiries.

## Run locally

```bash
npm install
npm run dev
```

`npm run dev` starts the API on port `3001` and the Vite dev server on port `3000`
(the dev server proxies `/api` to the API). Open http://localhost:3000.

Production build: `npm run build`.

## Structure

- `src/pages/` — routes (Home, Products, Product, Our Story, About, Partners, Contact)
- `src/components/site/` — homepage sections
- `src/data/products.js` — the nine flavors and their copy
- `src/lib/` — page metadata hook, shared helpers
- `server/index.js` — `POST /api/inquiries` (writes `data/inquiries.json`), `GET /api/health`
- `public/media/` — product photography (WebP)

Product imagery is generated studio photography; replace the files in `public/media`
with final brand photography when available.
