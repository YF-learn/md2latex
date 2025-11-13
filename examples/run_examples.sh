#!/bin/bash
python md2latex.py examples/article_example.md -o examples/article_output.tex --type article
python md2latex.py examples/beamer_example.md -o examples/beamer_output.tex --type beamer
