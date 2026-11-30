# Minimal makefile for Sphinx documentation
#

# You can set these variables from the command line, and also
# from the environment for the first two.
SPHINXOPTS    ?=
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = source
BUILDDIR      = build

# Put it first so that "make" without argument is like "make help".
help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help Makefile latexpdf latexpdf-light latexpdf-dark epub epub-auto epub-light epub-dark

latexpdf-light:
	@$(SPHINXBUILD) -b latex -d "$(BUILDDIR)/doctrees-light" -D doxtr_color_scheme=light -D doxtr_dark_mode=0 "$(SOURCEDIR)" "$(BUILDDIR)/latex-light" $(SPHINXOPTS) $(O)
	@$(MAKE) -C "$(BUILDDIR)/latex-light" all-pdf LATEXOPTS="-interaction=nonstopmode"
	@mkdir -p "$(BUILDDIR)/latex"
	@cp "$(BUILDDIR)/latex-light/doxtr.pdf" "$(BUILDDIR)/latex/doxtr-light.pdf"

latexpdf-dark:
	@$(SPHINXBUILD) -b latex -d "$(BUILDDIR)/doctrees-dark" -D doxtr_color_scheme=dark -D doxtr_dark_mode=1 "$(SOURCEDIR)" "$(BUILDDIR)/latex-dark" $(SPHINXOPTS) $(O)
	@$(MAKE) -C "$(BUILDDIR)/latex-dark" all-pdf LATEXOPTS="-interaction=nonstopmode"
	@mkdir -p "$(BUILDDIR)/latex"
	@cp "$(BUILDDIR)/latex-dark/doxtr.pdf" "$(BUILDDIR)/latex/doxtr-dark.pdf"

latexpdf: latexpdf-light latexpdf-dark

epub-auto:
	@$(SPHINXBUILD) -b epub -d "$(BUILDDIR)/doctrees-epub" -D doxtr_color_scheme=auto -D doxtr_dark_mode=0 -D epub_basename=doxtr "$(SOURCEDIR)" "$(BUILDDIR)/epub-auto" $(SPHINXOPTS) $(O)
	@mkdir -p "$(BUILDDIR)/epub"
	@cp "$(BUILDDIR)/epub-auto/doxtr.epub" "$(BUILDDIR)/epub/doxtr.epub"

epub-light:
	@$(SPHINXBUILD) -b epub -d "$(BUILDDIR)/doctrees-epub-light" -D doxtr_color_scheme=light -D doxtr_dark_mode=0 -D epub_basename=doxtr-light "$(SOURCEDIR)" "$(BUILDDIR)/epub-light" $(SPHINXOPTS) $(O)
	@mkdir -p "$(BUILDDIR)/epub"
	@cp "$(BUILDDIR)/epub-light/doxtr-light.epub" "$(BUILDDIR)/epub/doxtr-light.epub"

epub-dark:
	@$(SPHINXBUILD) -b epub -d "$(BUILDDIR)/doctrees-epub-dark" -D doxtr_color_scheme=dark -D doxtr_dark_mode=1 -D epub_basename=doxtr-dark "$(SOURCEDIR)" "$(BUILDDIR)/epub-dark" $(SPHINXOPTS) $(O)
	@mkdir -p "$(BUILDDIR)/epub"
	@cp "$(BUILDDIR)/epub-dark/doxtr-dark.epub" "$(BUILDDIR)/epub/doxtr-dark.epub"

epub: epub-auto epub-light epub-dark

# Catch-all target: route all unknown targets to Sphinx using the new
# "make mode" option.  $(O) is meant as a shortcut for $(SPHINXOPTS).
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
