"""Sphinx configuration for the NortheBridge appdocs hub.

Furo theme tuned to the NortheBridge "aurora" palette so the hub
matches both gitdocs.northebridge.com/luminalshine and each per-app
docset (e.g. LuminalShine) hosted under
appdocs.northebridge.com/projects/<slug>/.
"""

from __future__ import annotations

# -- Project ----------------------------------------------------------------

project = "NortheBridge Apps"
author = "NortheBridge"
copyright = "2026, NortheBridge"
release = "0.0.0"

# -- General ----------------------------------------------------------------

extensions = [
    "myst_parser",
    "sphinx.ext.intersphinx",
    "sphinx_copybutton",
    "sphinx_design",
]

source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
master_doc = "index"
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "linkify",
    "substitution",
    "tasklist",
]
myst_heading_anchors = 4

# -- HTML / Furo theme ------------------------------------------------------

html_theme = "furo"
html_title = "NortheBridge Apps"
html_static_path = ["_static"]
html_css_files = ["aurora.css"]

# Aurora palette — keep in lock-step with luminalshine/docs/conf.py.
_AURORA = {
    "bg_base": "#04060f",
    "bg_deep": "#070b1f",
    "blue_primary": "#1ec8ff",
    "blue_secondary": "#4a7dff",
    "violet": "#8a5cff",
    "teal": "#00e0c6",
    "text_primary": "#f3f6ff",
    "text_secondary": "rgba(225, 232, 255, 0.78)",
    "text_muted": "rgba(180, 195, 230, 0.65)",
    "border": "rgba(255, 255, 255, 0.12)",
    "glass": "rgba(20, 30, 60, 0.55)",
}

_FONT_STACK = (
    '"Inter", -apple-system, BlinkMacSystemFont, "Segoe UI Variable", '
    '"Segoe UI", system-ui, sans-serif'
)
_MONO_STACK = (
    '"JetBrains Mono", "Fira Code", SFMono-Regular, Menlo, '
    "Consolas, monospace"
)

_furo_vars = {
    "color-brand-primary": _AURORA["blue_primary"],
    "color-brand-content": _AURORA["blue_primary"],
    "color-background-primary": _AURORA["bg_base"],
    "color-background-secondary": _AURORA["bg_deep"],
    "color-background-hover": _AURORA["glass"],
    "color-background-border": _AURORA["border"],
    "color-foreground-primary": _AURORA["text_primary"],
    "color-foreground-secondary": _AURORA["text_secondary"],
    "color-foreground-muted": _AURORA["text_muted"],
    "color-foreground-border": _AURORA["border"],
    "color-link": _AURORA["blue_primary"],
    "color-link--hover": _AURORA["blue_secondary"],
    "color-link-underline": "transparent",
    "color-link-underline--hover": _AURORA["blue_secondary"],
    "color-highlight-on-target": "rgba(30, 200, 255, 0.18)",
    "color-admonition-background": _AURORA["bg_deep"],
    "color-sidebar-background": _AURORA["bg_deep"],
    "color-sidebar-background-border": _AURORA["border"],
    "color-sidebar-link-text": _AURORA["text_secondary"],
    "color-sidebar-link-text--top-level": _AURORA["text_primary"],
    "color-sidebar-item-background--current": _AURORA["glass"],
    "color-sidebar-item-background--hover": _AURORA["glass"],
    "font-stack": _FONT_STACK,
    "font-stack--monospace": _MONO_STACK,
}

html_theme_options = {
    "light_css_variables": _furo_vars,
    "dark_css_variables": _furo_vars,
    "sidebar_hide_name": False,
    "navigation_with_keys": True,
}

# -- Intersphinx: pull in per-app docsets so we can :doc: into them ---------
# Update this dict as new subprojects are added in the RTD admin UI.
intersphinx_mapping = {
    "luminalshine": (
        "https://appdocs.northebridge.com/projects/luminalshine/en/latest/",
        None,
    ),
}
