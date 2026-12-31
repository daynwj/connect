# Connect

Created: 2026-12-31 · Written for: Opus 5.6 · Replaces: 2026-12-11 version

Dayn Johnson's networking card, served at https://daynwj.github.io/connect/ by GitHub Pages.

- Opened from a scan or a link, it shows the card: photo, one line, a "See how I work with AI" text link at the end of that line, and Connect on LinkedIn, Save my contact, and Message me on Signal.
- Opened from the home-screen icon (start URL `?app=1`), it leads with a QR code that opens this same page, so someone can scan it from his phone.
- "Save my contact" downloads `dayn-johnson.vcf`: name, photo, the card line, and links to LinkedIn, the AI page and Signal. No phone number or email, on purpose.
- Above it, a dropdown ("Customize contact card notes") gives the visitor a free-text box starting with "Met at". If they type something, Save my contact builds a copy of the .vcf in their browser, with their words and the month and year added to the notes (for example "Met at Pulse 2026 · Dec 2026"). Nothing typed means the plain file downloads as before. The text never leaves their phone.
- One page, no analytics, no outside requests. The QR code is drawn inline and points only to this page.

Files: `index.html`, `manifest.webmanifest`, `pattern.svg` (Built to Bend, copied from the ai repo), `dayn.jpg` (headshot), `dayn-johnson.vcf` (contact card), icons (`apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `favicon-32.png`).

## Design

Same look as the AI site, since 2026-12-31: white page, square corners, Space Grotesk headings, and the Built to Bend pattern across the top. Red (#D40000) leads, blue (#0033A0) is structure, and apricot (#F2A65A) marks the human parts: the photo ring and the "how we met" box. Apricot is a fill, never text on white. The heading font is embedded in `index.html` (basic letters only, SIL Open Font License), so the page still makes no outside requests.

## Offline

`sw.js` keeps a copy of the card on the phone, so the home-screen app opens and shows the QR code with no signal. It's set up only when the page opens from the home-screen icon (`?app=1`), so nothing gets stored on a visitor's phone. It tries the network first and falls back to the saved copy after 3 seconds, so updates still show up. The person scanning the regular code still needs a connection to load the card.

For when they have no signal either, the home-screen app has a "No signal? Use my offline code" button. That code holds the contact itself (name, card line, LinkedIn, Connect link), so it saves with no internet. It leaves out the photo, Signal and "how we met" notes to stay easy to scan. If any of those details change, rebuild the `qrOffline` drawing in `index.html`.

## How I made this

The build story lives on the AI site at https://daynwj.github.io/ai/connect/, linked from a small footer line on the card. `how-i-made-this/` only forwards there, for anyone holding the old link.

## Presenter kit

`kit/` holds the QR code (PNG dark, PNG white, SVG), 16:9 and square "Connect with me" images in light and dark, and a text snippet for show notes. `kit/make_images.py` rebuilds the slide and square images. The page at /connect/kit/ isn't linked from the card and asks search engines not to index it.

If the Signal link is ever reset in Signal, update it in `index.html` and `dayn-johnson.vcf`.

## The QR code

Blue squares with the DJ monogram in the center, built at the highest error-correction level (H) so the logo can cover the middle and it still scans. Always dark on light: never invert it, since some phone cameras can't read light-on-dark codes. For dark slides, use `kit/qr-light.png`, which puts the code on a white card.
