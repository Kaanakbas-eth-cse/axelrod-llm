"""Build article/article.pdf. Run after ``python -m axllm figures``."""

from pathlib import Path

import typst

root = Path(__file__).resolve().parents[1]
output = root / "article" / "article.pdf"
typst.compile(root / "article" / "article.typ", output=output, root=root)
print(output.relative_to(root))
