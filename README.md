# Brightz website (design sample)

Static multi-page site for Brightz pressure washing, Myrtle Beach SC. No framework, no build step needed to deploy.
Pages: home, services (+4 service pages), gallery, service area, FAQ, about, contact, 404.

## Deploy (Cloudflare Pages)
Framework preset: None. Build command: none. Output directory: `/` (repo root).

## Edit content
Everything is generated from `tools/build.py` (services, FAQ, areas, phone, page copy).
Edit it, then run `python3 tools/build.py` and commit.

Anything shown in yellow [brackets] on the site is a placeholder to confirm with the owner.

## Before launch checklist
1. Replace sample images in `media/` with real Brightz photos (keep the file names, or update `tools/build.py`).
2. Fill every yellow [placeholder]: email, address, hours, license/insurance, reviews, owner story, service list, service area, FAQ answers.
3. Quote form: it currently opens a text message to (850) 582-5861 with the details filled in. To receive form leads by email instead, create a free Formspree (or similar) form and put its URL in `FORM_ENDPOINT` in `tools/build.py`.
4. Turn on indexing and generate the sitemap:
   `python3 tools/build.py --launch --url https://YOUR-DOMAIN`
   (Staging builds are `noindex` and `robots.txt` blocks crawlers.)
5. Add a Google Business Profile and link it from the site; add real reviews.
6. Connect the custom domain in Cloudflare Pages.

## Notes
- Fonts are self-hosted (Plus Jakarta Sans, OFL). Hero video is muted, looped, and paused for reduced-motion users.
- `_headers` sets security and caching headers on Cloudflare Pages.
