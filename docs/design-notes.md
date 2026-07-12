# Design notes

The Markdown fixtures define document structure. These specifications describe the reusable page system behind each reference PDF.

## Lumen Review newsletter

- Format: A4 portrait
- Typography: Lora for display text, IBM Plex Sans for body copy
- Palette: navy `#15385f`, coral `#e34234`, paper `#f6f3eb`, ink `#202a33`
- Structure: masthead, full-width issue artwork, two-column story body, centered folio
- Details: 32 pt column gap, 1 pt column rule, framed page, dark pull quote
- Source: [fixtures/lumen-review.md](../fixtures/lumen-review.md)
- Reference: [pdfs/lumen-review.pdf](../pdfs/lumen-review.pdf)

The two-column body is useful for editorial density, but headings and tables should remain unbroken. The hero image uses cover fitting so a replacement image can preserve the same page geometry.

## Aureum Fellowship certificate

- Format: A4 landscape
- Typography: EB Garamond for formal display text, Montserrat for labels and verification details
- Palette: navy `#172a46`, gold `#b78935`, ivory `#fffaf0`, slate `#344054`
- Structure: issuing institution, award text, recipient, signature and seal layer, QR verification, serial footer
- Details: double frame, guilloche background, high-error-correction QR code
- Source: [fixtures/aureum-fellowship.md](../fixtures/aureum-fellowship.md)
- Reference: [pdfs/aureum-fellowship.pdf](../pdfs/aureum-fellowship.pdf)

The verification URL should resolve to a stable credential record. Keep the printed serial beside the QR code so a recipient can still verify the document when scanning is unavailable.

The reference QR decodes to `https://example.com/verify/AUR-2026-0417`. It is a non-production placeholder and must be replaced for a real credential.

## Nocturne in Bloom invitation

- Format: A5 portrait
- Typography: DM Serif Display for the event name, Montserrat for details
- Palette: midnight green `#061713`, gold `#c6a15b`, ivory `#fff8e7`, mist `#eef4e9`
- Structure: full-page botanical artwork, event title, date and venue, dress code, RSVP QR
- Details: full-bleed background, centered content, restrained gold frame
- Source: [fixtures/nocturne-in-bloom.md](../fixtures/nocturne-in-bloom.md)
- Reference: [pdfs/nocturne-in-bloom.pdf](../pdfs/nocturne-in-bloom.pdf)

Keep the RSVP URL short and permanent. The background should preserve a quiet central area so replacement copy remains legible without image editing.

The reference QR decodes to `https://example.com/rsvp/NOCTURNE-2026`. It is a non-production placeholder and must be replaced for a real event.

## Reproduction checklist

1. Render the Markdown without design settings to verify hierarchy and page breaks.
2. Apply page size, orientation, margins, and frame.
3. Set display and body fonts before tuning spacing.
4. Add artwork with explicit dimensions and object fitting.
5. Add QR content last, then scan it from the final PDF at 100% scale.
6. Inspect the actual PDF, not only an HTML preview.
