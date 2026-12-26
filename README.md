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
- Password: the store's admin password (set at handover — change it any time from **Admin Panel → Login & password**).

The password is never written in the code or in `localStorage` as plain text. Only a salted SHA-256 hash is kept (`jrAdminCreds`), and old plain-text records are upgraded automatically.

Guests can browse, filter, search, open product pages and use the cart without signing in.

### Admin Panel (simple, child-friendly)

Signing in as admin opens the **Admin Panel** straight away. The same panel re-opens any time from the orange pencil button (bottom-right corner), the **Admin** button in the nav, or **? Help** in the edit bar while edit mode is on.

The panel has three big buttons and a 4-step guide:

1. **Add new laptop** — the full add form, built as 4 short steps:
   - **Step 1 – Laptop photo (required):** tap the big upload box and choose a photo from the phone or computer (or drag & drop it). JPG / PNG / WebP up to 12 MB — it is compressed automatically and shown in the preview. There is **no image-URL / link box anywhere**; photos are upload-only.
   - **Step 2 – Naam aur price (required):** laptop name and price (numbers only).
   - **Step 3 – Extra photos (optional):** gallery photos for the product page — tap **Add gallery photos**, select several at once; each thumbnail has an × to remove it.
   - **Step 4 – Specs & category (optional):** display, processor, RAM, storage, category checkboxes and the "New arrival" tag. Anything left blank falls back to sensible defaults.
   - **More details & description (optional):** battery, weight, thickness, ports, tagline and description (first line = heading, blank line = new paragraph).
   Press **Add laptop** — the laptop appears in the collection, hero carousel, search and product page straight away (if a search/filter was hiding it, the collection resets to "All laptops").
2. **Edit text, photos & prices** — turns on edit mode: a bar appears at the bottom and editable things get a dashed outline on hover. Tap anything on the page:
   - **Text / price** — product title, colourway, price, tagline, specs, section headings, hero labels, trust strip, scrolling strip, brands label, store address, footer copy → a small editor opens next to it; change and press **Save** (Enter saves).
   - **Store name / phone number** → renames the brand, page title and every WhatsApp / call link together.
   - **Photo** — product photo, store photo or logo → the editor shows the current photo, an **Upload new photo** button (tap or drag a file onto the preview) and **Reset to original photo** → **Save photo**. Upload-only; no URL field.
   - **Product text** also offers **Open product page**, **Edit full laptop** (same 4-step form, pre-filled, with the existing gallery photos — add/remove photos, change category or description) and **Delete this product**.
   - **Category chip** (All laptops, New arrivals, …) → rename or delete the filter button.
3. **Categories (filter buttons)** — add a new filter button (e.g. Gaming, HP, Dell), rename an existing one by typing a new name and pressing Enter, or delete it with ×. Tick a category for a laptop in Step 4 of the laptop form (or via **Edit full laptop**) to show it under that filter.

Panel footer: **Login & password** (change admin username/password or sign out), **Reset all changes** (restores the original store), **Sign out**. The edit bar's **Done** button (or the pencil) turns edit mode off.

Changes are saved in this browser's `localStorage` and are applied on every reload: products, text edits and categories under `jrAdminData`, admin login under `jrAdminCreds`, theme under `jrTheme`. Uploaded photos are stored compressed inside `jrAdminData`; if browser storage fills up, remove a few gallery photos or use a smaller image. Note: while edit mode is on, clicking a card or a filter chip edits it; turn edit mode off (or use **Open product page**) to browse normally.

> Note: the sign-in is a light lock for the store owner on this browser. Real multi-device protection needs a server-side login.

## Light / dark theme

The moon/sun button in the nav switches between the original ember look and a dark theme. On phones the switch sits in the menu. The choice is remembered (`jrTheme`), and the hero, shop, product pages, cart and map all follow it.

## Cart and WhatsApp checkout

Cart contents are stored in `localStorage` (`jrCart`) and survive reloads. **Checkout on WhatsApp** sends the full order to `+92 321 7685654`: product name, colourway, specs, quantity, line totals, order total and a photo link for each laptop.

- On phones, the order image (a single picture sheet of all laptops in the bag) is shared together with the order text through the share sheet — choose WhatsApp and the details + image go as one message.
- On computers, WhatsApp opens with the order text (photo links give a preview) and the same product image is copied to the clipboard: press **Ctrl+V** in the WhatsApp chat to attach it.
