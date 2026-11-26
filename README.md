# IA na prêÂ¡tica: 20 respostas

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="48" />
  <p><strong>Arckhé AI</strong></p>
</div>


**ê°Å¸â¡Â§ê°Å¸â¡Â· [PortuguêÂªs](README.md) êÂ· ê°Å¸â¡Âºê°Å¸â¡Â¸ [English](README.en.md) êÂ· ê°Å¸â¡Âªê°Å¸â¡Â¸ [EspaêÂ±ol](README.es.md)**

[![IA na prêÂ¡tica: 20 respostas](guia/assets/banner.jpg)](https://linnoff88-dev.github.io/

## O que êÂ©

Esta pêÂ¡gina reêÂºne 20 perguntas que aparecem toda semana entre quem trabalha com inteligêÂªncia artificial: como organizar as ferramentas no computador, onde estêÂ£o as oportunidades de serviêÂ§o, quanto dinheiro captar, como testar seguranêÂ§a com responsabilidade e qual modelo rodar na prêÂ³pria mêÂ¡quina. Cada pergunta tem uma resposta curta para quem tem pressa, uma explicaêÂ§êÂ£o para quem quer entender, uma imagem e uma ilustraêÂ§êÂ£o animada que resume a ideia. Quem quiser ir mais fundo clica em "Ler a explicaêÂ§êÂ£o detalhada" e abre a pêÂ¡gina da pergunta, com critêÂ©rios, um exemplo, o passo a passo e os erros comuns. Cada resposta tambêÂ©m aponta os projetos e cursos do ARCKHê sobre o mesmo tema. NêÂ£o precisa instalar nada: êÂ© sêÂ³ ler, na ordem ou pulando para o tema que interessa.

## ê°Å¸ââ PêÂ¡gina

PêÂ¡gina completa (PT/EN/ES): **https://linnoff88-dev.github.io/

## Como estêÂ¡ organizado

- `conteudo/pt.json` ê¢â¬â as 20 perguntas (pergunta, resposta curta, explicaêÂ§êÂ£o, pontos, ilustraêÂ§êÂ£o animada e `detalhe`, a explicaêÂ§êÂ£o detalhada) e os textos da pêÂ¡gina.
- `conteudo/relacionados.json` ê¢â¬â os projetos e cursos ARCKHê de cada pergunta (nome, link, descriêÂ§êÂ£o); `relacionados.en.json` e `.es.json` trazem as traduêÂ§êÂµes.
- `conteudo/en.json`, `conteudo/es.json` ê¢â¬â as traduêÂ§êÂµes, com a mesma estrutura.
- `conteudo/imagens.json` ê¢â¬â a cena de cada imagem (sem texto, vale para os 3 idiomas).
- `scripts/build.py` ê¢â¬â monta `guia/index.html`, `guia/en/` e `guia/es/`, e uma pêÂ¡gina por pergunta em `guia/p/q01/` ê¢â¬Â¦ (e `guia/en/p/`, `guia/es/p/`).
- `scripts/gerar-imagens.sh` ê¢â¬â gera as imagens pelo Codex.

- ê°Å¸âÂ¥ê¯Â¸Â Ferramentas e fluxos no computador
- ê°Å¸Â§Â­ PrêÂ³ximos meses e consultoria
- ê°Å¸âÂ° CaptaêÂ§êÂ£o de recursos
- ê°Å¸âºÂ¡ê¯Â¸Â Testes de seguranêÂ§a
- ê°Å¸Å½â Aprender seguranêÂ§a e falar com clientes
- ê°Å¸Â§Â© Sistemas de IA sob medida
- ê°Å¸Â§Â  Acesso a modelos e modelos locais
- ê°Å¸Â§Â° Ferramentas citadas

## Como atualizar

Edite `conteudo/pt.json`, traduza para `conteudo/en.json` e `conteudo/es.json` (tradutor central `ARCKHê-traduz`) e rode:

```bash
python3 scripts/build.py
```

Imagens novas: descreva a cena em `conteudo/imagens.json` e rode

```bash
scripts/gerar-imagens.sh q21
```

(gera sêÂ³ as que faltam, pelo Codex image_gen).

## O processo, do inêÂ­cio ao fim

1. ê°Å¸Â§Â  SessêÂ£o com o Nei: escolher as perguntas e reescrever as respostas em `conteudo/pt.json`.
1b. ê°Å¸Â¤â Subagentes escrevem a explicaêÂ§êÂ£o detalhada (`detalhe`) de cada pergunta; ê°Å¸Â§Â  escolher no catêÂ¡logo do portal os projetos e cursos de cada uma em `conteudo/relacionados.json` (links conferidos com `curl`).
2. ê°Å¸Â§Â  Descrever a cena de cada imagem em `conteudo/imagens.json`.
3. ê¢Å¡â¢ê¯Â¸Â `scripts/gerar-imagens.sh` ê¢â¬â Codex gera as imagens (4 em paralelo).
4. ê¢Å¡â¢ê¯Â¸Â `echo "<pedido>" | ARCKHê-traduz` ê¢â¬â traduz o JSON para EN e ES.
5. ê¢Å¡â¢ê¯Â¸Â `python3 scripts/build.py` ê¢â¬â monta as 3 pêÂ¡ginas e as 60 pêÂ¡ginas de explicaêÂ§êÂ£o detalhada.
6. ê¢Å¡â¢ê¯Â¸Â `gerar-banner.sh` (skill projetos-landing-guia) ê¢â¬â banners PT/EN/ES.
7. ê°Å¸Â§Â  Conferir no navegador (360 px e desktop) e publicar: `git push` (GitHub Pages pelo Actions).
8. ê°Å¸Â§Â  Portal (ARCKHê AI) e têÂ³pico no Telegram ARCKHê.IA.

---

[ARCKHê AI](https://ARCKHê AI)

---

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="32" />
  <p><strong>Arckhé AI</strong></p>
</div>