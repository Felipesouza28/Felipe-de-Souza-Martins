# Felipe Martins — Portfólio

Portfólio pessoal de desenvolvimento web, publicado com GitHub Pages.

**Site:** https://felipesouza28.github.io/Felipe-de-Souza-Martins/

## Perfil

Atuação profissional com criação, ajustes e manutenção de páginas em **WordPress e Elementor**. Desenvolvimento de projetos front-end com **HTML, CSS e JavaScript**.

## Tecnologias e práticas

- WordPress e Elementor
- HTML, CSS e JavaScript
- Git e GitHub
- Layout responsivo
- SEO on-page em aprimoramento

## Projetos em destaque

- [ClimaGestão](https://felipesouza28.github.io/Painel-de-Controle-Dashboard-/) — protótipo de painel para gestão de clientes de empresas de climatização.
- [Itechub](https://felipesouza28.github.io/Itechub_/) — plataforma acadêmica para localizar e conhecer assistências técnicas.
- [MatchBook](https://felipesouza28.github.io/match_book/) — protótipo acadêmico de catálogo e proposta de troca de livros.

## Estrutura do repositório

```text
.
├── .github/
│   └── workflows/
│       └── pages.yml
├── css/
│   └── portfolio.css
├── js/
│   └── main.js
├── scripts/
│   └── build_cv.py
├── .nojekyll
├── README.md
├── favicon.svg
└── index.html
```

### Arquivos e pastas

- `index.html` — conteúdo e estrutura da página.
- `css/portfolio.css` — estilos, responsividade, animações e efeitos visuais.
- `js/main.js` — menu mobile, parallax com respeito à preferência por movimento reduzido e ano automático no rodapé.
- `scripts/build_cv.py` — gera o currículo em PDF durante a publicação.
- `favicon.svg` — ícone do portfólio.
- `.github/workflows/pages.yml` — prepara e publica os arquivos no GitHub Pages.
- `.nojekyll` — informa ao GitHub Pages para não processar o site com Jekyll.

O PDF `curriculo.pdf` é gerado dentro do pacote de publicação; ele não precisa ficar versionado como arquivo separado na raiz.

## Desenvolvimento local

Com Python instalado, execute na raiz do repositório:

```bash
python -m http.server 8000
```

Depois, acesse [http://localhost:8000](http://localhost:8000).

## Publicação

Cada atualização na branch `main` aciona o workflow `.github/workflows/pages.yml`. Ele copia os arquivos necessários, gera o currículo com `scripts/build_cv.py` e publica o resultado no GitHub Pages.

O formulário de contato utiliza `mailto:` e o botão de WhatsApp abre uma conversa diretamente pelo link do WhatsApp.

## Currículo

O currículo público é disponibilizado em [curriculo.pdf](https://felipesouza28.github.io/Felipe-de-Souza-Martins/curriculo.pdf).
