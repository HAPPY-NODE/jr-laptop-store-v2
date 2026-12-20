# JR Laptop Store

A single-file, animated storefront for JR Laptop Store, Faisalabad. Built with vanilla HTML/CSS/JS and lightweight CSS animations. No build step and no runtime dependencies.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | The whole site (opening animation, hero, brands strip, shop, product detail pages, cart, sign-in, admin editor). Built from the parts below. |
| `assets/` | 12 transparent laptop renders (`lap-*.webp`), 12 thumbnails (`thumb-*.webp`), store photo (`store.jpg` — owner at the counter with the laptop shelves), small avatar crop (`store-avatar.webp`) and the brands strip (`brands.png`). |
| `404.html` | Custom not-found page. Vercel serves it automatically. |
| `vercel.json` | Vercel static-hosting config (clean URLs, headers). |
| `part_head.html` | Source: `<head>` + all CSS. |
| `part_body.html` | Source: all page markup. |
| `part_js.html` | Source: all JavaScript. |
| `assets.json` | Source: 12 laptop records + store photo path. |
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
- Password: the store's admin password (set at handover — change it any time from **Login details**).

The password is never written in the code or in `localStorage` as plain text. Only a salted SHA-256 hash is kept (`jrAdminCreds`), and old plain-text records are upgraded automatically.

Guests can browse, filter, search, open product pages and use the cart without signing in.

### Admin tools (pencil → click anything → edit)

After signing in as admin, an orange pencil button appears in the bottom-right corner.

1. **Click the pencil** → edit mode turns on. A small bar appears at the bottom; no big admin panel.
2. **Click any text on the page** — product title, colourway, price, tagline, specs, section headings, hero labels, trust strip, scrolling strip, brands label, store address, footer copy — and a small editor opens next to it. Change the text and press **Save** (Enter saves; Shift+Enter adds a new line).
3. **Click any product image, the hero avatar or the store photo** → change it with an upload (PNG/JPG/WebP, max 12 MB, auto-compressed) or an image URL, or **Reset to original image**. Only real image URLs (`https://…`, `data:image/…`) or local `assets/…` paths are accepted.
4. **Click the store name (nav / footer / sign-in) or the phone number** → rename the store or change the WhatsApp / call number; the brand, page title, WhatsApp order text and all phone links update together.
5. **Click a category chip** (All laptops, New arrivals, …) → rename the filter button or delete it.
6. **+ Category** in the edit bar adds a new filter button (e.g. Gaming, HP, Dell). Tick products into a category from the product form.
7. **+ Add product** in the edit bar opens the full product form: title, colourway, price, chip, display, RAM, storage, battery, weight, thickness, ports, tagline, **description** (first line = heading, blank line = new paragraph), categories, main image (upload or URL, with live preview) and **more gallery images** (several files at once or one URL per line; each can be removed with ×), plus a "New arrival" switch.
8. **Edit a full product**: click a product title / price / spec / picture → in the little editor press **Edit full product** to open the same form pre-filled, or **Open product page** to jump to that product page (tap the pencil there to edit the description text and the warranty lines directly).
9. **Delete a product** from the little editor (**Delete this product**).
10. **Login details** in the edit bar lets you change the admin username/password or sign out.
11. **Reset edits** restores the original store (removes all saved edits).
12. **Done** (or the pencil button again) turns edit mode off.

Changes are saved in this browser's `localStorage` and are applied on every reload: products, text edits and categories under `jrAdminData`, admin login under `jrAdminCreds`, theme under `jrTheme`. Note: while edit mode is on, clicking a card or a filter chip edits it; turn edit mode off (or use **Open product page**) to browse normally.

> Note: the sign-in is a light lock for the store owner on this browser. Real multi-device protection needs a server-side login.

## Light / dark theme

The moon/sun button in the nav switches between the original ember look and a dark theme. On phones the switch sits in the menu. The choice is remembered (`jrTheme`), and the hero, shop, product pages, cart and map all follow it.

## Cart and WhatsApp checkout

Cart contents are stored in `localStorage` (`jrCart`) and survive reloads. **Checkout on WhatsApp** sends the full order to `+92 321 7685654`: product name, colourway, specs, quantity, line totals, order total and a photo link for each laptop.

- On phones, the order image (a single picture sheet of all laptops in the bag) is shared together with the order text through the share sheet — choose WhatsApp and the details + image go as one message.
- On computers, WhatsApp opens with the order text (photo links give a preview) and the same product image is copied to the clipboard: press **Ctrl+V** in the WhatsApp chat to attach it.
