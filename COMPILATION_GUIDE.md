# Compilation Guide

This guide helps you compile the LaTeX template and verify it works correctly.

## Prerequisites

You need a LaTeX distribution installed:
- **Windows**: MiKTeX or TeX Live
- **macOS**: MacTeX
- **Linux**: TeX Live (install via package manager)

## Quick Start with VS Code

1. Install VS Code extension: **LaTeX Workshop**
2. Open `src/main.tex` in VS Code
3. Press `Ctrl+Alt+B` (Windows/Linux) or `Cmd+Option+B` (Mac) to build
4. PDF will be generated in the `out/` directory
5. Press `Ctrl+Alt+V` to view the PDF

The VS Code settings in `.vscode/settings.json` are pre-configured to use the correct output directory.

## Command Line Compilation

### Method 1: Using latexmk (Recommended)

```bash
cd src
latexmk -pdf -output-directory=../out main.tex
```

This handles all necessary compilation passes automatically.

### Method 2: Manual compilation with pdflatex

```bash
cd src

# First pass - generates auxiliary files
pdflatex -output-directory=../out main.tex

# Process bibliography
cd ../out
bibtex main
cd ../src

# Second pass - incorporates references
pdflatex -output-directory=../out main.tex

# Third pass - finalizes cross-references
pdflatex -output-directory=../out main.tex
```

## Viewing the Output

The compiled PDF will be at: `out/main.pdf`

## Troubleshooting

### Missing Packages

If you get errors about missing packages, you may need to install them:

**MiKTeX (Windows):**
- Missing packages are usually installed automatically on first use

**TeX Live (Linux/macOS):**
```bash
sudo tlmgr update --self
sudo tlmgr install <package-name>
```

Common packages that might need manual installation:
- physics
- siunitx
- pgfplots
- circuitikz
- braket
- cleveref

### Compilation Errors

1. **`File 'physics_style.sty' not found`**
   - Make sure you're running from the `src/` directory
   - Or use absolute paths

2. **Bibliography not showing**
   - Make sure to run bibtex after the first pdflatex pass
   - Check that `refs.bib` exists and is properly formatted

3. **Figures not appearing**
   - Check that image files exist in the `figures/` directory
   - Make sure file extensions are correct (.pdf, .png, .jpg)

### Clean Build

To remove all auxiliary files and rebuild from scratch:

```bash
cd src
latexmk -C -output-directory=../out
latexmk -pdf -output-directory=../out main.tex
```

## Verifying the Template

After successful compilation, check that the PDF includes:
- Title page with document information
- Table of contents
- All 8 main sections with examples
- Mathematical equations (properly formatted)
- Figures with TikZ diagrams
- Tables with data
- Code listings with syntax highlighting
- Bibliography at the end

## Package Versions

This template is tested with:
- TeX Live 2023 or later
- MiKTeX 23.0 or later
- pgfplots version 1.18
- siunitx version 3.0+

## Getting Help

If you encounter issues:
1. Check the error message in the log file (`out/main.log`)
2. Search for the error online (TeX StackExchange is very helpful)
3. Make sure all required packages are installed
4. Try compiling a minimal example first to isolate the issue

## Performance Tips

For large documents:
- Use `\includeonly{sections/specific_section}` to compile only specific sections during editing
- Use draft mode: `\documentclass[draft]{report}` to skip images
- Consider using incremental compilation in VS Code (LaTeX Workshop does this automatically)
