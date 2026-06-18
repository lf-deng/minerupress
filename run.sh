conda activate minerupress

cd math_books
minerupress export book.yml
mkdocs build --strict
mkdocs serve


# 修改md后
cd "D:\ECNU\postgraduate\Projects\minerupress\math_books"
mkdocs build --strict
# 本地确认
mkdocs serve
# 发布
wrangler pages deploy site --project-name math-books --branch main