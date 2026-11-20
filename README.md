# IA na prÃ¡tica: 20 respostas

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="48" />
  <p><strong>Arckhé AI</strong></p>
</div>


**ðŸ‡§ðŸ‡· [PortuguÃªs](README.md) Â· ðŸ‡ºðŸ‡¸ [English](README.en.md) Â· ðŸ‡ªðŸ‡¸ [EspaÃ±ol](README.es.md)**

[![IA na prÃ¡tica: 20 respostas](guia/assets/banner.jpg)](https://inematds.github.io/ia-20-respostas/guia/)

## O que Ã©

Esta pÃ¡gina reÃºne 20 perguntas que aparecem toda semana entre quem trabalha com inteligÃªncia artificial: como organizar as ferramentas no computador, onde estÃ£o as oportunidades de serviÃ§o, quanto dinheiro captar, como testar seguranÃ§a com responsabilidade e qual modelo rodar na prÃ³pria mÃ¡quina. Cada pergunta tem uma resposta curta para quem tem pressa, uma explicaÃ§Ã£o para quem quer entender, uma imagem e uma ilustraÃ§Ã£o animada que resume a ideia. Quem quiser ir mais fundo clica em "Ler a explicaÃ§Ã£o detalhada" e abre a pÃ¡gina da pergunta, com critÃ©rios, um exemplo, o passo a passo e os erros comuns. Cada resposta tambÃ©m aponta os projetos e cursos do INEMA sobre o mesmo tema. NÃ£o precisa instalar nada: Ã© sÃ³ ler, na ordem ou pulando para o tema que interessa.

## ðŸ“– PÃ¡gina

PÃ¡gina completa (PT/EN/ES): **https://inematds.github.io/ia-20-respostas/guia/**

## Como estÃ¡ organizado

- `conteudo/pt.json` â€” as 20 perguntas (pergunta, resposta curta, explicaÃ§Ã£o, pontos, ilustraÃ§Ã£o animada e `detalhe`, a explicaÃ§Ã£o detalhada) e os textos da pÃ¡gina.
- `conteudo/relacionados.json` â€” os projetos e cursos INEMA de cada pergunta (nome, link, descriÃ§Ã£o); `relacionados.en.json` e `.es.json` trazem as traduÃ§Ãµes.
- `conteudo/en.json`, `conteudo/es.json` â€” as traduÃ§Ãµes, com a mesma estrutura.
- `conteudo/imagens.json` â€” a cena de cada imagem (sem texto, vale para os 3 idiomas).
- `scripts/build.py` â€” monta `guia/index.html`, `guia/en/` e `guia/es/`, e uma pÃ¡gina por pergunta em `guia/p/q01/` â€¦ (e `guia/en/p/`, `guia/es/p/`).
- `scripts/gerar-imagens.sh` â€” gera as imagens pelo Codex.

- ðŸ–¥ï¸ Ferramentas e fluxos no computador
- ðŸ§­ PrÃ³ximos meses e consultoria
- ðŸ’° CaptaÃ§Ã£o de recursos
- ðŸ›¡ï¸ Testes de seguranÃ§a
- ðŸŽ“ Aprender seguranÃ§a e falar com clientes
- ðŸ§© Sistemas de IA sob medida
- ðŸ§  Acesso a modelos e modelos locais
- ðŸ§° Ferramentas citadas

## Como atualizar

Edite `conteudo/pt.json`, traduza para `conteudo/en.json` e `conteudo/es.json` (tradutor central `inema-traduz`) e rode:

```bash
python3 scripts/build.py
```

Imagens novas: descreva a cena em `conteudo/imagens.json` e rode

```bash
scripts/gerar-imagens.sh q21
```

(gera sÃ³ as que faltam, pelo Codex image_gen).

## O processo, do inÃ­cio ao fim

1. ðŸ§  SessÃ£o com o Nei: escolher as perguntas e reescrever as respostas em `conteudo/pt.json`.
1b. ðŸ¤– Subagentes escrevem a explicaÃ§Ã£o detalhada (`detalhe`) de cada pergunta; ðŸ§  escolher no catÃ¡logo do portal os projetos e cursos de cada uma em `conteudo/relacionados.json` (links conferidos com `curl`).
2. ðŸ§  Descrever a cena de cada imagem em `conteudo/imagens.json`.
3. âš™ï¸ `scripts/gerar-imagens.sh` â€” Codex gera as imagens (4 em paralelo).
4. âš™ï¸ `echo "<pedido>" | inema-traduz` â€” traduz o JSON para EN e ES.
5. âš™ï¸ `python3 scripts/build.py` â€” monta as 3 pÃ¡ginas e as 60 pÃ¡ginas de explicaÃ§Ã£o detalhada.
6. âš™ï¸ `gerar-banner.sh` (skill projetos-landing-guia) â€” banners PT/EN/ES.
7. ðŸ§  Conferir no navegador (360 px e desktop) e publicar: `git push` (GitHub Pages pelo Actions).
8. ðŸ§  Portal (inema.club) e tÃ³pico no Telegram INEMA.IA.

---

[INEMA.CLUB](https://inema.club)

---

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="32" />
  <p><strong>Arckhé AI</strong></p>
</div>