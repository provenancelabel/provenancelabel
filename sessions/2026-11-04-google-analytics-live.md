# Session: Google Analytics Live

**Date:** 2026-11-04 (checkpoint, continues `2026-11-03-agenda-analytics-and-plw-editing-phase.md`)
**Type:** Build / analytics

## What changed
- Shelton created the Provenance Label property in the Empathy Lab Google Analytics account. Measurement ID: `G-WD9E1JFW5M` (public; it's in every page's source).
- The Google tag goes right after `<head>` on the 11 public pages: `index.html`, `404.html`, `ai-prompt/`, `embedded/`, `install/`, `join/`, `register/`, `spec/`, `start/`, `presentations/`, `presentations/pl-writer-updates-1/`. Each file gained the same 9 lines. There's no shared header, so **any new page needs the tag pasted in by hand.**
- Left out on purpose: `googleinstall/` (unlisted, shelved) and `apps-script/plgen-connector/Sidebar.html` (runs inside Google Docs, not on the site).
- **Decision: disclose it.** Added to About in `index.html`, under the Contact line: "This site uses Google Analytics to count visits. No account or label data is sent to Google." Why: the site argues for disclosure, so tracking it quietly would contradict that. Before using that wording, checked that no page puts keys or other data in its URL (no `location.search`, `URLSearchParams` or key parameters), since GA records page URLs.

Commits: `19b5669` Log: agenda, Google Analytics prep and the PL Writer editing phase; `147e7f2` Add Google Analytics (G-WD9E1JFW5M) to site pages, with disclosure.

## Verified live
- The GitHub Pages deploy ran after the push. Shelton confirmed visits showing in GA Realtime.

## Open items
- **Needs Shelton's input:**
  - Which PL Writer editing ideas to build, and whether the label spec gets an editing line (v1.1). Details in the previous note.
  - Where the full HID reflection should live: the pl-writer repo, or an issue there.
  - Check the HID suggestion counts (13, 9, 1 + 4) before sharing the reflection.
  - Whether `sessions/` should stay public. `deploy.yml` uploads the whole repo (`path: .`), so every note is a URL on the site. Options: exclude it from the deploy, or move the site into a subfolder.
- **To do:**
  - In pl-writer: add the Tiptap Typography extension (em dashes, smart quotes).
- **Optional, later:**
  - Tag `googleinstall/` if it's ever linked again.
- Carried over:
  - **New target audience** for the Add-on/self-report approach. Still undefined.
  - Tier decision.
  - `registry#4` (Confidence scoring wiring).
  - Close `provenancelabel#32` (clasp is done).
  - Strip `debug_size_status` from `apps-script/plgen-connector/Code.gs`.
  - Student data privacy (SDPC/NDPA) research.
