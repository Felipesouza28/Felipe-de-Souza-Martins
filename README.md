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

## Estrutura do portfólio

- `index.html` — conteúdo e estrutura da página.
- `css/portfolio.css` — estilos, responsividade e efeitos visuais.
- `js/main.js` — navegação mobile, parallax com respeito à preferência por movimento reduzido e ano do rodapé.
- `favicon.svg` — ícone do portfólio.

## Desenvolvimento local

Com Python instalado, execute na raiz do repositório:

```bash
python -m http.server 8000
```

Depois, abra `http://localhost:8000`.

## Publicação

O workflow em `.github/workflows/pages.yml` publica o site no GitHub Pages a cada atualização da branch `main`, copiando diretamente `index.html`, `css/portfolio.css`, `js/main.js` e `favicon.svg` para o pacote de publicação.

O formulário de contato utiliza `mailto:` e não depende de backend.


## Currículo

O currículo público em PDF é gerado durante a publicação do GitHub Pages a partir de `assets/curriculo.pdf.b64` e fica disponível em [curriculo.pdf](https://felipesouza28.github.io/Felipe-de-Souza-Martins/curriculo.pdf).
