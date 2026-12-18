# JR Laptop Store

A single-file, animated storefront for JR Laptop Store, Faisalabad. Built with vanilla HTML/CSS/JS + Three.js (WebGL) for the hero. No build step, no runtime dependencies except the Three.js CDN.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | The whole site (hero, shop, product detail pages, cart, sign-in, admin editor). ~164 KB, built from the parts below. |
| `assets/` | 12 laptop renders, 12 thumbnails, store photo as separate files (lazy-loaded). |
| `404.html` | Custom not-found page. Vercel serves it automatically. |
| `vercel.json` | Vercel static-hosting config (clean URLs, headers). |
| `part_head.html` | Source: `<head>` + all CSS. |
| `part_body.html` | Source: all page markup. |
| `part_js.html` | Source: all JavaScript. |
| `assets.json` | Source: 12 laptop renders + real store photo, base64-encoded. |
| `assemble.py` | Rebuilds `index.html` from the parts. |

## Rebuild

```bash
python assemble.py
```

## Deploy to Vercel

Option A — CLI:

```bash
npm i -g vercel
vercel login
vercel --prod
```

Option B — Git: import this repository in Vercel, framework preset **Other**, build command empty, output directory `.` (root). Deploy.

## Sign in

Small person icon in the top-right nav.

- Username: `admin`
- Password: `jradmin2026`

Guests can browse, filter, search, open product pages and use the cart without signing in.

### Admin tools

After signing in, an orange pencil button appears at the bottom-right:

- **Click** → Store admin panel: edit/delete products, add a new product, manage categories, edit site details, **change admin email/password**, sign out.
- **Double-click** → Toggle *edit mode*. While on, click any product title, description or image on the site to edit it in place.

Product images can be changed from the **Image** button in the admin product list (or by clicking an image in edit mode). Upload a file (PNG/JPG/WebP, max 12 MB — auto-downscaled to 1300px JPEG to keep the site fast) or paste a direct image URL. **Reset to original image** restores the default. Changes appear on cards, product pages and the hero.

Admin login credentials are stored in `localStorage` under `jrAdminCreds` and can be changed in the **Site** tab of the admin panel (default: `admin` / `jradmin2026`). All product/site edits are saved under `jrAdminData`. To reset, clear both keys in browser devtools.

## Cart

Cart contents are stored in `localStorage` (`jrCart`) and survive reloads. The checkout button opens WhatsApp with the order pre-filled to `+92 321 7685654`.
