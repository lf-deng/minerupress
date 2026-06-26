cd math_books
conda activate minerupress
mkdocs build --strict
mkdocs serve
wrangler pages deploy site --project-name math-books --branch main


#  new url
wrangler pages deploy site --project-name mathematical-analysis --branch main