# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Doxtr Documentation'
copyright = '2026, Doxtr Doc'
author = 'Doxtr Doc'

version = '0.5.7'
release = '0.5.7'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'doxtr_theme_aubergine',
    'sphinx.ext.intersphinx',
    'sphinx.ext.todo',
    'sphinxcontrib.bibtex',
    'sphinx_diagrams',
    'sphinxcontrib.drawio',
    'sphinxcontrib.plantuml',
    'sphinxcontrib.httpdomain',
    'sphinxcontrib.openapi',
    'sphinxcontrib.icon',
    'doxtr_d2',
    'doxtr_xlink',
    'doxtr_data_core',
    'doxtr_roadmap',
    'doxtr_smart_table',
    'doxtr_secops',
    'doxtr_doto',
    'doxtr_hugo',
    'doxtr_music',
    'doxtr_prez',
    'sphinx_needs',
]

templates_path = ['_templates']
exclude_patterns = []

language = 'en'

numfig = True  # Enable numbered figures

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'doxtr_atlas'
html_static_path = ['_static']
html_css_files = ['dox-downloads.css']
html_theme_options = {
    'repo_url': 'https://github.com/doxtr/dox',
    'social_links': [
        {'name': 'GitHub', 'url': 'https://github.com/doxtr/dox', 'icon': 'github'},
    ],
    'navigation_depth': 4,
}

# -- Options for EPUB output -------------------------------------------------

epub_theme = 'doxtr_epub_atlas'
epub_basename = 'doxtr'
epub_title = 'Doxtr Documentation'
epub_author = author
doxtr_epub_cover_style = {
    'subtitle': 'User Guide, Extensions, and Theme Mastery',
}

# -- Options for intersphinx extension ---------------------------------------
# https://www.sphinx-doc.org/en/master/usage/extensions/intersphinx.html#configuration

intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
}

# -- Options for todo extension ----------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/extensions/todo.html#configuration

todo_include_todos = True

# Configure allowed tags and their display names for xlink directives
xlink_allowed_tags = {
    'rst': ('reStructuredText', 'These are links to reStructuredText documentation.'),
    'diagramming': ('Diagramming', 'These are links to diagramming documentation.'),
}

# Dynamic Tag Patterns (regex-based validation)
# For identifier-style tags that follow a pattern but vary in their specific value.
# Uses re.fullmatch() — patterns must match the entire tag string.
# Format: r'regex-pattern': ('Category Name', 'Description')
xlink_allowed_tag_patterns = {
    r'dr:\d{4}': ('Decision Record', 'Decision record identifiers.'),
    r'bib:[a-z]+:.*': ('BibTeX', 'BibTeX metadata tags.'),
}

# Configure the bibliography file to generate from xlink entries
# In this example the bib entries are saved in a file named 'bib.xlink',
# but the annotations can be added to any xlink entry in any file.
xlink_generate_bib = 'references.bib'
xlink_global_search = True

# -- Latex elements, Title Page, and Part Backgrounds ------------------------
latex_toplevel_sectioning = "part"
latex_documents = [
    ('index', 'doxtr.tex', 'Doxtr Documentation', 'Doxtr Doc', 'manual'),
]

doxtr_title_page = {
    'light': {
        'background_image': 'assets/title_bg.png',
        'page_color': 'dd:dark_aubergine',
        'color_opacity': '0.20',
        'subtitle': 'User Guide, Extensions, and Theme Mastery',
    },
    'dark': {
        'background_image': 'assets/title_bg_dark.png',
        'page_color': 'dd:dark_aubergine',
        'color_opacity': '0.18',
        'subtitle': 'User Guide, Extensions, and Theme Mastery',
    },
}

doxtr_parts = {
    'light': {
        1: {'image': 'assets/parts/part1_panda_guide.png'},
        2: {'image': 'assets/parts/part2_panda_basics.png'},
        3: {'image': 'assets/parts/part3_panda_extensions.png'},
        4: {'image': 'assets/parts/part4_panda_mastery.png'},
    },
    'dark': {
        1: {'image': 'assets/parts/part1_panda_guide_dark.png'},
        2: {'image': 'assets/parts/part2_panda_basics_dark.png'},
        3: {'image': 'assets/parts/part3_panda_extensions_dark.png'},
        4: {'image': 'assets/parts/part4_panda_mastery_dark.png'},
    },
}
doxtr_image_exclude_patterns = ['title_bg*.png']

# -- Options for bibtex extension
bibtex_bibfiles = ['references.bib']

######################################
#     sphinx-needs configuration     #
######################################

needs_build_json = True
needs_types = [
    {
        "directive": "dr",
        "title": "Decision Record",
        "prefix": "_DR",  # prefix for auto-generated IDs
        "style": "rectangle",  # style for the type in diagrams
        "color": "#BFD8D2",  # color for the type in diagrams
    },
    {
        "directive": "req",
        "title": "Requirement",
        "prefix": "REQ-",
        "style": "node",
        "color": "#99CCFF",
    },
    {
        "directive": "spec",
        "title": "Specification",
        "prefix": "SPEC-",
        "style": "node",
        "color": "#FEDCD2",
    },
]
needs_id_regex = r'^[a-zA-Z0-9_-]+$'  # IDs can only contain letters, numbers, underscores, and hyphens

# Available from sphinx-needs 7.0.0
needs_fields = {
    "xlink": {
        "description": "Documentation link",
        "schema": {
            "type": "string",
        },
        "nullable": True
    },
    "documentation": {
        "description": "Documentation link",
        "schema": {
            "type": "string",
        },
        "nullable": True
    },
    "python-docs": {
        "description": "Python documentation link",
        "schema": {
            "type": "string",
        },
        "nullable": True
    },
    "duration": {
        "description": "Estimated task duration in days (used by needgantt)",
        "schema": {
            "type": "integer",
        },
        "nullable": True
    },
    "completion": {
        "description": "Completion percentage 0-100 (used by needgantt)",
        "schema": {
            "type": "integer",
        },
        "nullable": True
    }
}

# This is a custom setting that integrates with the xlink extension, and allows you to specify which xlink fields should be processed by the xlink extension. This is necessary because the xlink extension needs to know which fields contain xlink references, so it can process them correctly.
xlink_needs_string_link_options = ['xlink', 'documentation']

#################################
#    PlantUML configuration     #
#################################

if os.path.isfile("/usr/share/plantuml/plantuml.jar"):
    plantuml = "java -Djava.awt.headless=true -jar /usr/share/plantuml/plantuml.jar"
plantuml_output_format = "svg"
plantuml_latex_output_format = "png"
# --- END PlantUML CONFIGURATION ---

#################################
#     Draw.io configuration     #
#################################

# See https://pypi.org/project/sphinxcontrib-drawio/
# Force the extension to strictly run its own background Xvfb setup
drawio_headless = True
drawio_no_sandbox = True
drawio_disable_gpu = True
drawio_builder_export_format = {
    "html": "svg",
    "epub": "svg",
    "latex": "pdf",
    "latexpdf": "pdf",
    "docx": "png",
}
drawio_default_export_scale = 100
drawio_default_transparency = True
# --- END Draw.io CONFIGURATION ---

#######################################
#     doxtr-roadmap configuration     #
#######################################

doxtr_roadmap_figure = True
# --- END doxtr-roadmap CONFIGURATION ---

#######################################
#       doxtr-doto configuration      #
#######################################

doto_auto_archive = False
doto_sync_on_build = False
doto_auto_create_json = False
doto_json_file = ".doto/tasks.json"
# --- END doxtr-doto CONFIGURATION ---

########################################
#   doxtr-data-core & smart-table      #
########################################

doxtr_period_calendars = {
    "current-pi": {
        "file": "extensions/smart-table/files/deliverables.xlsx",
        "sheet": "PI Calendar",
        "section": "PI",
        "on_miss": "future",
    },
    "freeze-window": "extensions/smart-table/files/pi-calendar.rsti",
}
doxtr_business_days = ["monday", "tuesday", "wednesday", "thursday", "friday"]
doxtr_query_functions = {
    "ceil": "math.ceil",
}
doxtr_smart_table_interactive = True
doxtr_smart_table_dynacsv_compat = True
# --- END doxtr-data-core & smart-table CONFIGURATION ---

#######################################
#      doxtr-secops configuration     #
#######################################

doxtr_secops_source = "extensions/secops/files/homelab_enterprise_csv"
doxtr_secops_today = "2026-10-20"
doxtr_secops_period_calendars = {
    "secops-pi": {"file": "extensions/secops/files/pi_sprints.csv", "section": "PI"},
    "secops-sprint": {"file": "extensions/secops/files/pi_sprints.csv", "section": "Sprint"},
}
# --- END doxtr-secops CONFIGURATION ---

#######################################
#      doxtr-prez configuration       #
#######################################

doxtr_prez_transition = "slide"
doxtr_prez_transition_speed = "default"
doxtr_prez_background_transition = "fade"
doxtr_prez_aspect_ratio = "16:9"
doxtr_prez_export_beamer_pdf = True
doxtr_prez_pdf_embed_mode = "frames"
doxtr_prez_youtube_privacy_enhanced = True
# --- END doxtr-prez CONFIGURATION ---
