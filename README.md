# Markdown to PDF templates and fixtures

Open Markdown fixtures, design notes, preview images, and real rendered PDFs for three document types that generic print themes usually handle poorly:

- Editorial newsletters
- Verifiable certificates with QR codes
- Event invitations with custom artwork

The fixtures are vendor-neutral Markdown. The reference PDFs were rendered by [MarkdownToPDFConverter.com](https://markdowntopdfconverter.com/) using saved custom templates with typography, artwork, page geometry, and reusable brand settings.

## Reference gallery

| Newsletter | Certificate | Invitation |
| --- | --- | --- |
| [![Lumen Review newsletter](previews/lumen-review.webp)](pdfs/lumen-review.pdf) | [![Aureum Fellowship certificate](previews/aureum-fellowship.webp)](pdfs/aureum-fellowship.pdf) | [![Nocturne in Bloom invitation](previews/nocturne-in-bloom.webp)](pdfs/nocturne-in-bloom.pdf) |
| [Markdown](fixtures/lumen-review.md) - [PDF](pdfs/lumen-review.pdf) - [live template](https://markdowntopdfconverter.com/templates/newsletter-pdf-template) | [Markdown](fixtures/aureum-fellowship.md) - [PDF](pdfs/aureum-fellowship.pdf) - [live template](https://markdowntopdfconverter.com/templates/certificate-pdf-template) | [Markdown](fixtures/nocturne-in-bloom.md) - [PDF](pdfs/nocturne-in-bloom.pdf) - [live template](https://markdowntopdfconverter.com/templates/invitation-pdf-template) |

These are downloadable PDF files, not HTML mockups. Use them as visual regression references or as test inputs when comparing Markdown-to-PDF renderers.

## Repository map

```text
fixtures/   Portable Markdown source
pdfs/       Reference PDF output
previews/   First-page WebP renders
assets/     Artwork used by the custom templates
api/        Minimal Node.js, Python, and cURL examples
docs/       Reproducible design specifications
```

## Reproduce an export

Create an API key in the [dashboard](https://markdowntopdfconverter.com/dashboard/api-keys), then run either example:

```bash
export MD2PDF_API_KEY="your_api_key"
node api/render.mjs fixtures/lumen-review.md lumen-review.pdf
```

```bash
export MD2PDF_API_KEY="your_api_key"
python3 api/render.py fixtures/aureum-fellowship.md aureum-fellowship.pdf
```

The examples default to the built-in `executive` layout. To use a saved custom design, set both `MD2PDF_TEMPLATE_ID` and `MD2PDF_CUSTOM_TEMPLATE_ID`:

```bash
export MD2PDF_TEMPLATE_ID="creative"
export MD2PDF_CUSTOM_TEMPLATE_ID="your_saved_template_uuid"
node api/render.mjs fixtures/nocturne-in-bloom.md invitation.pdf
```

See the [API documentation](https://markdowntopdfconverter.com/api-docs) for request limits, template IDs, response headers, and error handling.

## What Markdown controls

Markdown supplies the document hierarchy and content. The exact reference designs also use saved template settings:

- Page size, orientation, margins, frames, and backgrounds
- Heading and body font families
- Color palette and spacing rhythm
- Positioned artwork, seals, and signatures
- Certificate verification and RSVP QR codes

The reusable specifications are recorded in [docs/design-notes.md](docs/design-notes.md). No proprietary font files are included.

The QR codes in the reference PDFs deliberately use `example.com` placeholder URLs. Replace them with permanent verification or RSVP records before producing a real document.

## Use cases

You can use these files to:

- Compare pagination, tables, blockquotes, and typography across PDF engines
- Build visual regression tests for a document pipeline
- Prototype a recurring company newsletter or event series
- Test certificate verification workflows before adding recipient data
- Demonstrate a Markdown-to-PDF API integration without inventing sample content

## Contributing

New fixtures are welcome when they include realistic Markdown, a real PDF output, a first-page preview, and a short design rationale. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
