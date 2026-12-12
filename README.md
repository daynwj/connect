# Connect

Created: 2026-12-11 · Written for: Opus 5.5 · Replaces: 2026-12-10 version

Dayn Johnson's networking card, served at https://daynwj.github.io/connect/ by GitHub Pages.

- Opened from a scan or a link, it shows the card: photo, one line, a "See how I work with AI" text link at the end of that line, and Connect on LinkedIn, Save my contact, and Message me on Signal.
- Opened from the home-screen icon (start URL `?app=1`), it leads with a QR code that opens this same page, so someone can scan it from his phone.
- "Save my contact" downloads `dayn-johnson.vcf`: name, photo, the card line, and links to LinkedIn, the AI page and Signal. No phone number or email, on purpose.
- Above it, a dropdown ("Customize contact card notes") gives the visitor a free-text box starting with "Met at". If they type something, Save my contact builds a copy of the .vcf in their browser, with their words and the month and year added to the notes (for example "Met at Pulse 2026 · Dec 2026"). Nothing typed means the plain file downloads as before. The text never leaves their phone.
- One page, no analytics, no outside requests. The QR code is drawn inline and points only to this page.

Files: `index.html`, `manifest.webmanifest`, `dayn.jpg` (headshot), `dayn-johnson.vcf` (contact card), icons (`apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `favicon-32.png`).

## How I made this

The build story lives on the AI site at https://daynwj.github.io/ai/connect/, linked from a small footer line on the card. `how-i-made-this/` only forwards there, for anyone holding the old link.

## Presenter kit

`kit/` holds the QR code (PNG dark, PNG white, SVG), 16:9 and square "Connect with me" images in light and dark, and a text snippet for show notes. The page at /connect/kit/ isn't linked from the card and asks search engines not to index it.

If the Signal link is ever reset in Signal, update it in `index.html` and `dayn-johnson.vcf`.

## The QR code

Blue squares with the DJ monogram in the center, built at the highest error-correction level (H) so the logo can cover the middle and it still scans. Always dark on light: never invert it, since some phone cameras can't read light-on-dark codes. For dark slides, use `kit/qr-light.png`, which puts the code on a white card.
