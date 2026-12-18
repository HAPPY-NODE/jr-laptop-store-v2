# JR Laptop Store

A single-file, animated storefront for JR Laptop Store, Faisalabad. Built with vanilla HTML/CSS/JS + Three.js (WebGL) for the hero. No build step, no runtime dependencies except the Three.js CDN.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | The whole site (hero, shop, product detail pages, cart, sign-in, admin editor). Built from the part files below. |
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

- **Click** → Store admin panel: edit/delete products, add a new product, manage categories, edit site details, sign out.
- **Double-click** → Toggle *edit mode*. While on, click any product title, description or image on the site to edit it in place.

All admin changes are saved in the browser's `localStorage` under `jrAdminData` and survive reloads. Use the admin panel to export/reset if needed. To reset, clear that key in browser devtools.

## Cart

Cart contents are stored in `localStorage` (`jrCart`) and survive reloads. The checkout button opens WhatsApp with the order pre-filled to `+92 321 7685654`.
