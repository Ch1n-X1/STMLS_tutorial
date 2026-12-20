"""Build the documentation from the same notebooks that readers run on GitHub."""
from pathlib import Path
import json

project = "STMLS"
author = "STMLS contributors"
language = "en"
extensions = ["myst_nb"]
nb_execution_mode = "off"
nb_merge_streams = True
exclude_patterns = ["README.md", "**/.ipynb_checkpoints/**", "_build"]
html_theme = "sphinx_rtd_theme"
html_title = "STMLS documentation"
html_short_title = "STMLS"
html_static_path = ["_static"]
html_css_files = ["stmls.css"]
html_theme_options = {
    "navigation_depth": 2,
    "collapse_navigation": True,
    "prev_next_buttons_location": "bottom",
    "style_nav_header_background": "#185d83",
}
html_show_sourcelink = False
html_copy_source = False
html_show_sphinx = False
html_show_copyright = False
html_last_updated_fmt = None
html_domain_indices = False
html_use_index = False

docs = Path(__file__).resolve().parent
target = docs / "notebooks"
target.mkdir(exist_ok=True)
for notebook in sorted((docs.parent / "notebooks").glob("*.ipynb")):
    content = json.loads(notebook.read_text(encoding="utf-8"))
    first = content["cells"][0]
    intro = "".join(first["source"])
    url = f"https://github.com/Ch1n-X1/STMLS_tutorial/blob/main/notebooks/{notebook.name}"
    intro, heading, rest = intro.partition("\n## ")
    links = f"[Open on GitHub]({url}) · [Input data and credits](../inputs.md)"
    first["source"] = intro.rstrip() + "\n\n" + links + "\n" + heading + rest
    (target / notebook.name).write_text(
        json.dumps(content, ensure_ascii=False), encoding="utf-8"
    )

(docs / "inputs.md").write_text(
    (docs.parent / "notebooks" / "inputs" / "README.md").read_text(encoding="utf-8"),
    encoding="utf-8",
)
