cd math_books
mkdocs build --strict
mkdocs serve
npx wrangler pages deploy site --project-name math-books --branch main