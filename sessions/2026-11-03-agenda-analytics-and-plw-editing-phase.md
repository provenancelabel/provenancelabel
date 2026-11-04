# Session: Morning Agenda, Google Analytics Prep and the PL Writer Editing Phase

**Date:** 2026-11-03 (continues `2026-08-21-google-install-pivot-and-scrap-decision.md`, 74 days later)
**Type:** Planning / audit / product thinking

## Context
A short session. It started with `/agenda`, moved to whether the site has Google Analytics, and ended with feedback from the Helper-ID session where Shelton used PL Writer (PLW) to write the first Helper-ID post. No code changed in this repo.

The last note here was 74 days old. Since then the only commit in this repo was `4fcee0e` (the `/presentations` page and "PL-Writer Updates #1"), and active PL work had moved to the pl-writer repo.

## Agenda block
```
**PL** — Next: none current — last note 2026-08-21
Waiting on me: who the new audience is (people who need provenance for their job/reputation); tier decision
Stale: newest note is 74 days old
Unnoted: 1 commit since last note — /presentations page + "PL-Writer Updates #1"
```

## Google Analytics: audit
- **The site has no analytics.** A search of every HTML, JS, Markdown and text file found no Google tag (`gtag`, `googletagmanager`, a `G-…` or `UA-…` ID) and no other tool (Plausible, Umami, Fathom, Cloudflare Insights). `git log --all -S gtag` is empty, so a tag was never added.
- **Contact email:** the site uses `shelton@empathylab.io` in three places: `index.html:236` (About), `index.html:241` (mailto link), `join/index.html:348` (lost API key FAQ). No `@provenancelabel.org` address appears anywhere in the repo, which matches Shelton's understanding that none is in use.
- **Not checkable from this repo:** registrar/DNS account for provenancelabel.org, the registry's outgoing email sender (lives in `plgen-registry` on the Droplet), any hosting-level analytics (e.g. Cloudflare Web Analytics, which needs no code).

## Google Analytics: plan (not started)
Shelton asked to add GA to PL under the Empathy Lab GA account. Blocked on the measurement ID, which only Shelton can create:
1. GA → **Admin**, Empathy Lab account selected.
2. **Create → Property**, "Provenance Label". (Recommended over adding a stream to an existing Empathy Lab property, so PL's numbers stay separate.)
3. **Data streams → Web**, the exact domain the site is served from.
4. Copy the `G-` Measurement ID.

Then the tag goes into the `<head>` of each page; there's no shared header template. Pages to tag: `index.html`, `404.html`, `ai-prompt/`, `embedded/`, `install/`, `join/`, `register/`, `spec/`, `start/`, `presentations/`, `presentations/pl-writer-updates-1/`. Proposed to leave out `googleinstall/` (unlisted, shelved) and `apps-script/plgen-connector/Sidebar.html` (runs in Google Docs, not on the site).

The site has no privacy page. Recommended a short line in the footer or About saying the site uses Google Analytics, since the site argues for disclosure and quiet tracking would contradict that.

## PL Writer editing phase: feedback from the Helper-ID session
Source: a reflection written by the Helper-ID Claude session on 2026-11-03, about the post "Why I'm Building Helper-ID" ([PL-000037](https://registry.provenancelabel.org/PL-000037), 64% human / 36% AI, about 1 hour 8 minutes in one PLW session). The original file was in that session's temporary scratchpad and will disappear. This section is the record of it.

**How the piece was made, in four phases:**
1. **Scaffold.** Claude sent one draft of about 700 words with bracketed prompts, one of them required, for the personal story only Shelton could tell. Shelton inserted it. That insert is the whole 36% AI.
2. **Fill.** Shelton wrote the core of the piece himself and replaced every prompt with his own material.
3. **Edit.** Shelton asked Claude to point out problems, not rewrite. Three review rounds, given in chat, not in PLW: about 13 suggestions plus a privacy flag, then 9, then 1 must-fix plus 4 (counts come from the HID session's own replies and are unverified). They included a fact check (the "look for the helpers" quote was Fred Rogers' mother's advice, wrong in both the scaffold and the Helper-ID homepage copy). Shelton made every change himself; he took most, adapted some, skipped some.
4. **Publish.** Claude built the web page from the final draft, formatting only.

**What the label got right and missed:** it accurately records who typed which characters. It doesn't show the editing at all: the label says "1 message sent, 1 used." A reader can't tell this piece from one where someone pasted AI text and typed a little around it.

**Friction:** suggestions lived in chat, so Shelton had to find each spot in the other window. Nothing recorded which suggestions were taken, changed or skipped. Shelton couldn't type an em dash, and the workaround put one inside the email address, which round 3 caught.

**Ideas, in the order recommended:**
1. **Em dash and smart-quote help** in the editor (Tiptap's Typography extension). Cheap; would have prevented a real bug.
2. **Fill in label roles from what happened** (scaffold sent and inserted, draft read N times). The Roles field was "Not specified."
3. **Suggestions anchored to sentences:** a `suggest_edit` connector tool, comment-style marks, writer marks each applied or dismissed. Start without "insert the AI's fix" and without suggestion types.
4. **An editing line on the label**, e.g. "Edited with AI review: 3 rounds, 30 suggestions, 21 applied by the writer." Wait until #3 exists so the counts are real. It's a spec change in this repo (v1.1).
5. **Scaffold mode** with required prompts. Skip; bracketed prompts already worked.

## Decisions
- None made yet. Recommendations above are Claude's; Shelton hasn't chosen.
- **Proposed, for the open questions:** keep two buckets (human/AI) and describe the process, rather than adding an "AI-influenced human" bucket, which would make the standard harder to explain. Keep declined suggestions in the private record; the public label shows counts at most.

## Lesson: notes that live in another session's scratchpad
The HID reflection was only saved in a temporary scratchpad. **Next time:** when one project's session writes feedback for another, save it to the target repo (or an issue) before the session ends.

## Open items
- **Needs Shelton's input:**
  - GA Measurement ID (steps above), and whether to add the privacy line and what it says.
  - Whether to tag `googleinstall/` too.
  - Which PLW editing ideas to take on; whether the label spec gets an editing line (v1.1).
  - Check the suggestion counts (13, 9, 1 + 4) against memory before sharing the reflection.
  - Where the full reflection should live: pl-writer repo, or an issue on pl-writer with ideas #1–#3 as a checklist.
- **To do:**
  - Once the ID is in: add the Google tag to the 11 pages listed above, commit, confirm hits in GA Realtime.
  - In pl-writer: add the Tiptap Typography extension (idea #1).
- Carried over:
  - **New target audience** for the Add-on/self-report approach: people who need provenance for their job and reputation. Still undefined.
  - Tier decision.
  - `registry#4` (Confidence scoring wiring).
  - Close `provenancelabel#32` (clasp is done).
  - Strip `debug_size_status` from `apps-script/plgen-connector/Code.gs`.
  - Student data privacy (SDPC/NDPA) research.
