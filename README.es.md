# IA en la práctica: 20 respuestas

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![IA en la práctica: 20 respuestas](https://linnoff88-dev.github.io/arckhe-ia-20-respostas/guia/)](https://linnoff88-dev.github.io/arckhe-ia-20-respostas/

## Qué es

Esta página reúne 20 preguntas que aparecen cada semana entre quienes trabajan con inteligencia artificial: cómo organizar las herramientas en la computadora, dónde están las oportunidades de servicios, cuánto dinero captar, cómo probar la seguridad de forma responsable y qué modelo ejecutar en la propia máquina. Cada pregunta tiene una respuesta breve para quienes tienen prisa, una explicación para quienes quieren entender, una imagen y una ilustración animada que resume la idea. Quien quiera profundizar hace clic en "Leer la explicación detallada" y abre la página de la pregunta, con criterios, un ejemplo, el paso a paso y los errores comunes. Cada respuesta también enlaza los proyectos y cursos de ARCKHÉ sobre el mismo tema. No hace falta instalar nada: solo hay que leer, en orden o saltando al tema que interesa.

## 📖 Página

Página completa (PT/EN/ES): **https://linnoff88-dev.github.io/arckhe-ia-20-respostas/

## Cómo está organizado

- `conteudo/pt.json` — las 20 preguntas (pregunta, respuesta corta, explicación, puntos, ilustración animada y `detalhe`, la explicación detallada) y los textos de la página.
- `conteudo/relacionados.json` — los proyectos y cursos de ARCKHÉ de cada pregunta (nombre, enlace, descripción); `relacionados.en.json` y `.es.json` traen las traducciones.
- `conteudo/en.json`, `conteudo/es.json` — las traducciones, con la misma estructura.
- `conteudo/imagens.json` — la escena de cada imagen (sin texto, sirve para los 3 idiomas).
- `scripts/build.py` — arma `guia/index.html`, `guia/en/` y `guia/es/`, y una página por pregunta en `guia/p/q01/` … (y `guia/en/p/`, `guia/es/p/`).
- `scripts/gerar-imagens.sh` — genera las imágenes con Codex.

- 🖥️ Herramientas y flujos en la computadora
- 🧭 Próximos meses y consultoría
- 💰 Captación de recursos
- 🛡️ Pruebas de seguridad
- 🎓 Aprender sobre seguridad y hablar con clientes
- 🧩 Sistemas de IA a medida
- 🧠 Acceso a modelos y modelos locales
- 🧰 Herramientas mencionadas

## Cómo actualizar

Edita `conteudo/pt.json`, tradúcelo a `conteudo/en.json` y `conteudo/es.json` (traductor central `ARCKHÉ-traduz`) y ejecuta:

```bash
python3 scripts/build.py
```

Imágenes nuevas: describe la escena en `conteudo/imagens.json` y ejecuta

```bash
scripts/gerar-imagens.sh q21
```

(solo se generan las que faltan, con Codex image_gen).

## El proceso, de principio a fin

1. 🧠 Sesión con Nei: elegir las preguntas y reescribir las respuestas en `conteudo/pt.json`.
1b. 🤖 Subagentes escriben la explicación detallada (`detalhe`) de cada pregunta; 🧠 elegir en el catálogo del portal los proyectos y cursos de cada una en `conteudo/relacionados.json` (enlaces verificados con `curl`).
2. 🧠 Describir la escena de cada imagen en `conteudo/imagens.json`.
3. ⚙️ `scripts/gerar-imagens.sh` — Codex genera las imágenes (4 en paralelo).
4. ⚙️ `echo "<pedido>" | ARCKHÉ-traduz` — traduce el JSON a EN y ES.
5. ⚙️ `python3 scripts/build.py` — arma las 3 páginas y las 60 páginas de explicación detallada.
6. ⚙️ `gerar-banner.sh` (skill projetos-landing-guia) — banners PT/EN/ES.
7. 🧠 Revisar en el navegador (360 px y escritorio) y publicar: `git push` (GitHub Pages con Actions).
8. 🧠 Portal (ARCKHÉ AI) y tema en el grupo de Telegram ARCKHÉ.IA.

---

[ARCKHÉ AI](https://linnoff88-dev.github.io/arckhe-ai/)
