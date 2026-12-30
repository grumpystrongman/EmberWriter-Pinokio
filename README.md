# EmberWriter for Pinokio

## December 30, 2026 - Linux/macOS installation recovery

EmberWriter no longer aborts installation when Ollama is missing on Linux or
macOS (including the reported Arch Linux failure). Core writing and editing
do not require Ollama. Native Ollama installations are reused; the automatic
standalone runtime remains Windows x64 only. On other platforms install Ollama
separately using the [Linux instructions](https://docs.ollama.com/linux) or
[macOS download](https://ollama.com/download/mac), then select **Install writing
model (if missing)** if you want local AI.

If a previous installation failed before the menu showed **Update**, close its
running terminal, refresh the launcher from Pinokio, or run `git pull --ff-only`
in the existing `EmberWriter-Pinokio.git` launcher folder, then retry **Install**.
Do not delete your existing `data/`, `demo-data/`, or backups. A Vite chunk-size
warning alone is not an installation failure.

Cross-platform launcher contracts are covered by tests; full fresh-device
Pinokio installation and optional audio/GPU features on every OS still require
real-device acceptance.

## December 1, 2026 - Offline Spelling & Grammar

Click **Update** in Pinokio. In **Write**, choose **ABC Spelling & Grammar**, then **Check draft**. The same panel is available in **Studio > Working Draft**. Harper checks English spelling and grammar locally without relying on native browser spellcheck or an AI model. Select US or UK English, review individual suggestions, ignore findings, or add intentional words to your local dictionary. Manuscript corrections preserve supported formatting and remain undoable.

![Spelling suggestions in the manuscript editor](media/updates/proofreading/01-manuscript-spelling.png)

![Proofreading in Studio](media/updates/proofreading/03-studio-spelling.png)

Tested using the installed Pinokio launcher and application on Windows with synthetic manuscripts. [Application fix and CI results](https://github.com/grumpystrongman/EmberWriter/pull/168).

## December 1, 2026 - Scene delivery verification hotfix

In Pinokio, click **Update**, then open **Studio > Scene Writer**. The new **Verify scene delivery** checkbox is enabled by default and remembers your preference. If the optional delivery check is too restrictive for your draft, uncheck it. Rejected manuscript prose is preserved as a clearly labeled partial/unverified draft when usable text remains; the author can review or continue it. This change is not a guarantee of model quality.

![Actual EmberWriter Studio screenshot showing the new unchecked Verify scene delivery option](media/updates/scene-delivery-verification.png)

The launcher automatically fetches the corrected application source from main. [Application fix and CI results](https://github.com/grumpystrongman/EmberWriter/pull/167).

## Market Directory and Submission Studio

Click **Update** in Pinokio, then open **Submit → Market Directory**. Search 2,804 book publishers and filter researched listings by genre, submission route, guidelines availability, and packet availability. Start a packet from a publisher with bundled settings, or review the official requirements when a listing needs confirmation. EmberWriter keeps its private authorship review out of the submission ZIP.

Publisher coverage varies. The directory flags listings that need research and identifies agent-only routes where known. EmberWriter checks tracked guidelines weekly while the app runs.

[See the application update](https://github.com/grumpystrongman/EmberWriter/pull/129)

> **November 8, 2026 — EmberWriter Author-First Public Preview**  
> The Series Vault, source-approved Canon Graph, temporal knowledge, Continuity Guardian, Consequence Map, professional Ember research, and Recovery Center are now available in the public application source installed by this Pinokio launcher. Automated Windows verification passed (623 backend tests passed, 2 skipped in the final full local run; synthetic Pinokio private/demo isolation and hosted desktop/mobile UI passed). This is a **public preview, not a certified production or zero-data-loss release**: complete human-edited novel proofing, whole-audiobook listening, and fresh-device Pinokio GUI acceptance remain outstanding. Back up important writing to a separate encrypted drive before beta use.  
>
> **[Watch the 10-minute feature tour (1080p MP4)](https://github.com/grumpystrongman/EmberWriter/releases/download/emberwriter-author-first-demo-2026-11-07/EmberWriter-Author-First-10-Minute-Demo.mp4)** · [View the video and captions release](https://github.com/grumpystrongman/EmberWriter/releases/tag/emberwriter-author-first-demo-2026-11-07) · [Pinokio one-click install source](https://github.com/grumpystrongman/EmberWriter-Pinokio)  
>
> **Install/update:** In Pinokio, use *Download from URL* and enter `https://github.com/grumpystrongman/EmberWriter-Pinokio`; existing users can use *Update*. **Choose DEMO first** to try the product without using your personal writing. PRIVATE is a separate local library. Optional writing models require separate installation and explicit choice.
>
> **Recovery reminder:** Local snapshots are not off-device disaster protection. Configure a verified independent encrypted mirror and test restoration before trusting the preview with irreplaceable books.


## New in RC2: Audio Director (November 2026)

EmberWriter now creates a **separate audiobook-only performance manuscript** with source-linked dialogue, named character voices, editable emotional-delivery cues and a pre-render check that blocks unknown speakers rather than silently switching to the narrator. CMU/IPA pronunciation, natural chapter-heading pauses, and verified incremental neural-audio caching are preserved. **Kokoro expressive emotion remains limited; Fish performance rehearsal is experimental.**

![Audiobook Production Studio — seven tools always visible](media/rc2/audio-production-studio.png)

![Audio Director overview](media/rc2/audio-director-overview.png)

![Voice attribution and delivery controls](media/rc2/audio-director-character-casting.png)

**Listen to the original synthetic demo:** [Mara and Ivo (20s)](media/rc2/sample-01-mara-ivo-dialogue.mp3) · [Rescue decision (22s)](media/rc2/sample-02-rescue-decision.mp3) · [Multi-character dialogue (26s)](media/rc2/sample-03-multiple-character-voices.mp3).

[Read the full RC2 Pinokio announcement](docs/RC2-PINOKIO-ANNOUNCEMENT.md) · [Application RC2 notes](https://github.com/grumpystrongman/EmberWriter/blob/main/RELEASE_NOTES_RC2.md)

RC2 is a public **release candidate**, not an approved commercial audiobook. The 70 dialogue passages in the 3-chapter test have assigned speakers (30 editor-suggested assignments pending author review). The new draft recordings still require human listening approval. Full backend suite: **559 passed**; frontend production build: passed. Existing Pinokio users can click **Update** to get the updated source.

A one-click local **author-led, full-book writing studio** (Windows x64 is the original tested setup; Linux/macOS can install the core without Ollama). Bring your premise, world, characters and creative direction; EmberWriter can propose the outline and draft the whole novel while you edit, redirect and approve every chapter. The application also includes local writing-quality diagnostics, continuity reviews, PDF/EPUB/DOCX publishing tools and offline Windows audiobook narration (WAV/MP3). The first-run fictional demonstration is safely separate from your private library.

## Simplified, tested interface

The desktop starts with Write, Studio, Plan, Analyze and Publish, with less-frequently-used tools behind **More**. Plan is organized into four task groups instead of eleven competing tabs; publishing has six focused stages. At narrow window sizes, Write, Plan and Publish stay directly accessible. A synthetic-only visual smoke test verifies the layout at 1440, 900 and 390 pixels without opening or uploading private manuscripts.

## What's included

- **Book Production Conductor:** one durable author-led flow from chapter planning through queued draft generation, opt-in independent reader critiques, mandatory author decisions, whole-book editorial checks and publishing handoff. Includes local checkpoint history and a Prompt Context Inspector.
- **Book Studio:** author-approved whole-book drafting, background generation, pause/resume, chapter editing and local reader critique.
- **Whole-Book Editorial Board:** consolidated Prose Editor and Style Bible scan, reader/arc coverage, chapter priorities, author-approved batch corrections, and exportable editorial review.
- **Prose Editor + Style Bible:** offline mechanical grammar suggestions, terminology consistency, reviewable exceptions, and rollback snapshots.
- **Revision Workbench:** evidence-backed suggestions and author-approved side-by-side alternatives.
- **Story Arc Investigator + Dossier:** opt-in local AI analysis of narrative decisions, consequences, relationships and possible foreshadowing, all tied to exact source quotes.
- **Manuscript Intelligence + Voiceprint Lab:** cross-chapter observations and comparison against your preferred authored prose rhythm.
- **Production Readiness Gate:** a written author sign-off on draft, continuity, proofreading, Binder and metadata warnings.
- **Recoverable M4B export:** chapter-marked AAC encoding runs as a background per-project job with progress, pause-before-start, startup recovery by re-encoding, subprocess cancellation on shutdown, and download when complete. Offline RMS and low-amplitude passage observations are now included; this is not noise-floor or retailer certification.
- **Audio mastering inspection:** optional offline per-chapter LUFS/true-peak/LRA measurements, cached by current audio SHA-256, and optional separate two-pass leveled chapter-marked M4B. This is an author-listening tool, not a retail mastering certificate.
- **Audiobook direction:** private spoken-name substitutions, per-chapter narrator and pacing profiles, timestamped proof-listening notes, and an author-controlled QC gate. Heavy writing, review and narration steps coordinate through a single-server-process resource slot; multi-worker and external model sessions are not globally locked.
- **Audiobook Workshop:** offline Windows SAPI narration for one chapter or a persistent Binder-ordered whole-book queue, configurable speech pacing, pause/resume and restart recovery. WAV/MP3 chapter packages, version-aware technical audio readiness checks, and optional locally encoded **chapter-marked M4B** exports via FFmpeg/FFprobe. The audio remains private and is not a professional mastered recording.

This is a local-first writing and book-production studio. AI and heuristic observations are advisory; professional grammar certification, studio-quality multi-voice audiobook mastering, and retailer acceptance are not implied. New features are released through the public application repository and installed using **Update** in Pinokio.

## Install with Pinokio

1. Install Pinokio 8 or later for your platform. Windows x64 is the original tested setup; Linux/macOS launcher contracts are covered by tests but full-device acceptance is pending.
2. Choose **Download from URL** (or **Ask Pinokio → Download**, depending on your version).
3. Enter `https://github.com/grumpystrongman/EmberWriter-Pinokio` and install this launcher.
4. Click **Install**. The launcher clones the public application source from `https://github.com/grumpystrongman/EmberWriter`, creates a Python 3.11 environment, installs backend dependencies, builds the frontend and reuses native Ollama if available. On Windows x64 it attempts standalone Ollama provisioning; the writing studio can install without it.
5. After installation, click **Start DEMO (sample stories only)**, then **Open DEMO**. You can separately select **Start PRIVATE (your manuscripts)** and **Open PRIVATE**.
6. Optionally choose **Install writing model (if missing)**. Model downloads may be large. Models are not automatically pulled on launch.

Both services bind only to `127.0.0.1`. The chosen port changes between sessions. Launch from Pinokio instead of bookmarking a particular port.

## What first-run demo includes

The original, all-ages science-fantasy sample **The Lanterns of Asterfall** is created **locally during installation**. It contains sample chapters, character dossiers, a screenplay, world bible, timeline, relationships, scene cards, research notes, revision checkpoints, a sample AI Studio prompt, and nine corkboard cards. The demo uses no customer or author's private writing.

Run `python seed_showcase.py --offline` from a backend environment if the demo needs to be re-created; rerunning will not overwrite an existing demo. This mode invokes the local app in process, with no external HTTP call.

## Storage isolation and privacy

- **DEMO:** `demo-data/`, an independent project and knowledge database.
- **PRIVATE:** `data/`, a separate project and knowledge database.
- **Preferences:** `app/.ember/`, local app runtime settings. Model services (Ollama) and dependencies are shared between workspaces.
- `backups/` stores verified snapshots of both data directories when updating.

No private projects, personal databases, backups, credentials, model weights, or machine logs are included in this repository. The install pulls application source and dependencies from the public internet. The app can also support configurable model providers, so **localhost binding does not guarantee that model prompts never leave the machine**. For private use, choose a local model, verify provider URLs, and restrict outbound connectivity if needed. Do not expose the local servers to an untrusted network.

The demo disables historical project recovery, arbitrary local-folder importing, and project restore/import endpoints. This is application-level isolation, **not a security sandbox**; both processes run under the user's OS account.

## Updating and backup

**Update** stops both servers, verifies a snapshot of the personal and demo data directories, fast-forwards the application and launcher repositories, and rebuilds dependencies. **Reinstall dependencies** leaves data intact. Do not delete `data/` or `demo-data/` when updating. Keep an independent backup outside the launcher folder.

If you choose to migrate an existing local EmberWriter checkout, an optional ignored `config.local.json` may provide its path **before installation**:
```json
{"source": "C:\\path\\to\\EmberWriter"}
```
Without that file, a new installation starts with a new empty private library, separate from the installed demo.

## Developer tests

Run `node test-menu.js` to check Pinokio menu script syntax, launcher modes, and URL capture; run `python -m unittest test-deployment -v` using a compatible Python environment. Both tests use synthetic data.

Project source: https://github.com/grumpystrongman/EmberWriter

## Distribution

This repository contains only the Pinokio launcher and an original synthetic showcase generator. Pinokio can import public GitHub script repositories from their URL. Inclusion in the curated/verified Pinokio directory is a separate review process and is not guaranteed.
