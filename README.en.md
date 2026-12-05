# AI in Practice: 20 Answers

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![AI in Practice: 20 Answers](https://linnoff88-dev.github.io/arckhe-ia-20-respostas/guia/)](https://linnoff88-dev.github.io/arckhe-ia-20-respostas/

## What it is

This page brings together 20 questions that come up every week among people who work with artificial intelligence: how to organize tools on your computer, where service opportunities are, how much money to raise, how to test security responsibly, and which model to run on your own machine. Each question has a short answer for people in a hurry, an explanation for those who want to understand, an image, and an animated illustration that sums up the idea. If you want to go deeper, click "Read the detailed explanation" to open the question's own page, with decision criteria, an example, step-by-step actions and common mistakes. Each answer also links to the ARCKHÉ projects and courses on the same topic. There’s nothing to install: just read in order or jump to the topic that interests you.

## 📖 Page

Full page (PT/EN/ES): **https://linnoff88-dev.github.io/arckhe-ia-20-respostas/

## How it is organized

- `conteudo/pt.json` — the 20 questions (question, short answer, explanation, key points, animated illustration and `detalhe`, the detailed explanation) and the page texts.
- `conteudo/relacionados.json` — the ARCKHÉ projects and courses for each question (name, link, description); `relacionados.en.json` and `.es.json` hold the translations.
- `conteudo/en.json`, `conteudo/es.json` — translations, same structure.
- `conteudo/imagens.json` — the scene for each image (no text, works for all 3 languages).
- `scripts/build.py` — builds `guia/index.html`, `guia/en/` and `guia/es/`, plus one page per question in `guia/p/q01/` … (and `guia/en/p/`, `guia/es/p/`).
- `scripts/gerar-imagens.sh` — generates the images with Codex.

- 🖥️ Tools and workflows on your computer
- 🧭 The coming months and consulting
- 💰 Fundraising
- 🛡️ Security testing
- 🎓 Learning security and talking to clients
- 🧩 Custom AI systems
- 🧠 Model access and local models
- 🧰 Tools mentioned

## How to update

Edit `conteudo/pt.json`, translate it into `conteudo/en.json` and `conteudo/es.json` (central translator `ARCKHÉ-traduz`) and run:

```bash
python3 scripts/build.py
```

New images: describe the scene in `conteudo/imagens.json` and run

```bash
scripts/gerar-imagens.sh q21
```

(only missing ones are generated, via Codex image_gen).

## The process, start to finish

1. 🧠 Session with Nei: pick the questions and rewrite the answers in `conteudo/pt.json`.
1b. 🤖 Subagents write each question's detailed explanation (`detalhe`); 🧠 pick the related projects and courses from the portal catalog in `conteudo/relacionados.json` (links checked with `curl`).
2. 🧠 Describe each image scene in `conteudo/imagens.json`.
3. ⚙️ `scripts/gerar-imagens.sh` — Codex generates the images (4 in parallel).
4. ⚙️ `echo "<request>" | ARCKHÉ-traduz` — translates the JSON into EN and ES.
5. ⚙️ `python3 scripts/build.py` — builds the 3 pages and the 60 detailed-explanation pages.
6. ⚙️ `gerar-banner.sh` (projetos-landing-guia skill) — PT/EN/ES banners.
7. 🧠 Check in the browser (360 px and desktop) and publish: `git push` (GitHub Pages via Actions).
8. 🧠 Portal (ARCKHÉ AI) and a topic in the ARCKHÉ.IA Telegram group.

---

[ARCKHÉ AI](https://linnoff88-dev.github.io/arckhe-ai/)
