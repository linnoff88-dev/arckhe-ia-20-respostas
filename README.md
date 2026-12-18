# IA na prática: 20 respostas

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![IA na prática: 20 respostas](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-ia-20-respostas/guia/index.html)

## O que é

Esta página reúne 20 perguntas que aparecem toda semana entre quem trabalha com inteligência artificial: como organizar as ferramentas no computador, onde estão as oportunidades de serviço, quanto dinheiro captar, como testar segurança com responsabilidade e qual modelo rodar na própria máquina. Cada pergunta tem uma resposta curta para quem tem pressa, uma explicação para quem quer entender, uma imagem e uma ilustração animada que resume a ideia. Quem quiser ir mais fundo clica em "Ler a explicação detalhada" e abre a página da pergunta, com critérios, um exemplo, o passo a passo e os erros comuns. Cada resposta também aponta os projetos e cursos do ARCKHÉ AI sobre o mesmo tema. Não precisa instalar nada: é só ler, na ordem ou pulando para o tema que interessa.

## 📖 Página

Página completa (PT/EN/ES): **https://linnoff88-dev.github.io/arckhe-ia-20-respostas/guia/**

## Como está organizado

- `conteudo/pt.json` — as 20 perguntas (pergunta, resposta curta, explicação, pontos, ilustração animada e `detalhe`, a explicação detalhada) e os textos da página.
- `conteudo/relacionados.json` — os projetos e cursos ARCKHÉ AI de cada pergunta (nome, link, descrição); `relacionados.en.json` e `.es.json` trazem as traduções.
- `conteudo/en.json`, `conteudo/es.json` — as traduções, com a mesma estrutura.
- `conteudo/imagens.json` — a cena de cada imagem (sem texto, vale para os 3 idiomas).
- `scripts/build.py` — monta `guia/index.html`, `guia/en/` e `guia/es/`, e uma página por pergunta em `guia/p/q01/` … (e `guia/en/p/`, `guia/es/p/`).
- `scripts/gerar-imagens.sh` — gera as imagens pelo Codex.

- 🖥️ Ferramentas e fluxos no computador
- 🧭 Próximos meses e consultoria
- 💰 Captação de recursos
- 🛡️ Testes de segurança
- 🎓 Aprender segurança e falar com clientes
- 🧩 Sistemas de IA sob medida
- 🧠 Acesso a modelos e modelos locais
- 🧰 Ferramentas citadas

## Como atualizar

Edite `conteudo/pt.json`, traduza para `conteudo/en.json` e `conteudo/es.json` (tradutor central `arckhe-traduz`) e rode:

```bash
python3 scripts/build.py
```

Imagens novas: descreva a cena em `conteudo/imagens.json` e rode

```bash
scripts/gerar-imagens.sh q21
```

(gera só as que faltam, pelo Codex image_gen).

## O processo, do início ao fim

1. 🧠 Sessão com o Nei: escolher as perguntas e reescrever as respostas em `conteudo/pt.json`.
1b. 🤖 Subagentes escrevem a explicação detalhada (`detalhe`) de cada pergunta; 🧠 escolher no catálogo do portal os projetos e cursos de cada uma em `conteudo/relacionados.json` (links conferidos com `curl`).
2. 🧠 Descrever a cena de cada imagem em `conteudo/imagens.json`.
3. ⚙️ `scripts/gerar-imagens.sh` — Codex gera as imagens (4 em paralelo).
4. ⚙️ `echo "<pedido>" | arckhe-traduz` — traduz o JSON para EN e ES.
5. ⚙️ `python3 scripts/build.py` — monta as 3 páginas e as 60 páginas de explicação detalhada.
6. ⚙️ `gerar-banner.sh` (skill projetos-landing-guia) — banners PT/EN/ES.
7. 🧠 Conferir no navegador (360 px e desktop) e publicar: `git push` (GitHub Pages pelo Actions).
8. 🧠 Portal (https://linnoff88-dev.github.io/arckhe-ia-20-respostas/guia/) e tópico no Telegram ARCKHÉ AI.IA.

---

[ARCKHÉ AI](https://linnoff88-dev.github.io/arckhe-ia-20-respostas/guia/index.html)
