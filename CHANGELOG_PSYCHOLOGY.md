# Psychology Template Summary - What Changed

This document summarizes the transformation from a physics template to a psychology template with full APA 7th edition compliance.

## Major Changes

### 1. Citation System ⭐ **MOST IMPORTANT**
**Before**: `natbib` with numeric citations
**After**: `biblatex-apa` with full APA 7th edition compliance

**Why this matters**: APA 7th edition is the standard for psychology publications. The old system could not produce proper APA citations.

**Key features**:
- Narrative citations: `\textcite{key}` → "Author (2020)"
- Parenthetical citations: `\parencite{key}` → "(Author, 2020)"
- Automatic "et al." for 3+ authors
- Proper ampersand (&) usage in parenthetical citations
- Correct reference list formatting
- Uses Biber backend (not BibTeX)

### 2. Document Structure
**Before**: Physics report structure with chapters
```latex
\documentclass[a4paper,11pt,twoside,openright]{report}
```

**After**: Psychology paper structure with sections
```latex
\documentclass[a4paper,12pt,oneside]{article}
```

**New sections**:
- `01_introduction.tex` - Literature review and hypotheses
- `02_method.tex` - Participants, materials, procedure, design
- `03_results.tex` - Statistics, tables, figures
- `04_discussion.tex` - Interpretation and implications

### 3. Style Package
**Before**: `physics_style.sty` with physics-specific packages
**After**: `psychology_style.sty` with psychology research features

**Removed packages**:
- `physics` - Physics notation (derivatives, vectors)
- `braket` - Quantum mechanics notation
- `circuitikz` - Circuit diagrams
- `feynmp` - Feynman diagrams

**Added/Emphasized**:
- `biblatex-apa` - APA citations
- `setspace` - Double spacing for APA
- Custom statistical commands
- APA-style section formatting
- Hypothesis/prediction environments

### 4. Page Layout (APA Compliance)
**Before**: Physics document layout
- 2.5cm margins
- Two-sided printing
- Colored hyperlinks

**After**: APA 7th edition layout
- 1-inch (2.54cm) margins on all sides
- One-sided (manuscript style)
- No colored links (APA prefers clean appearance)
- Double spacing by default
- Running head in header
- Page numbers on right

### 5. Statistical Reporting Commands (New!)
Custom commands for APA-style statistics:

```latex
\stat{t}{58}{3.45}{< .001}    % t(58) = 3.45, p < .001
\MSD{25.3}{4.2}                % M = 25.3, SD = 4.2
\CI{95}{2.3}{4.7}              % 95% CI [2.3, 4.7]
```

### 6. VS Code Configuration
**Updated for Biber**:
- Added Biber tool configuration
- Created alternative build recipe with explicit Biber steps
- Configured latexmk to use Biber automatically
- Added `.latexmkrc` for proper Biber detection

### 7. References (refs.bib)
**Before**: Physics articles from particle physics journals
**After**: Psychology references with proper APA fields

**Example psychology entries added**:
- Journal articles (Bandura, Kahneman & Tversky)
- Textbooks (Myers & DeWall)
- Book chapters (Dweck)
- Dissertations
- APA Publication Manual
- Group authors (Open Science Collaboration)

### 8. Mathematical Notation
**Before**: Extensive physics notation (quantum mechanics, vectors, operators)
**After**: Statistics-focused notation

**Kept**:
- Basic math packages (`amsmath`, `amssymb`)
- Statistical symbols (useful for psychology)

**Removed**:
- Physics-specific commands (`\ket`, `\bra`, `\comm`)
- Vector calculus operators
- Quantum mechanics notation

**Added**:
- Statistical notation helpers (`\pval`, `\tstat`, `\Fstat`, `\chisq`)

## What Stayed the Same

### Still Included
- TikZ for diagrams (useful for conceptual models, path diagrams)
- Code listings (R, Python, SPSS instead of C++, MATLAB)
- Professional tables with `booktabs`
- Figure management
- Cross-referencing with `cleveref`
- Modular file structure

### File Organization
- Source files still in `src/`
- Output still in `out/`
- Figures still in `src/figures/`
- Sections still in `src/sections/`
- References still in `src/refs.bib`

## Compilation Changes

### Before (Physics)
```bash
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

### After (Psychology)
```bash
pdflatex main.tex
biber main      # ← Changed from bibtex to biber
pdflatex main.tex
pdflatex main.tex
```

### Or use latexmk (Recommended)
```bash
latexmk -pdf main.tex
```
This automatically detects and uses Biber.

## Migration Guide

If you have an existing document using the old template:

### Step 1: Update Style Package
Replace:
```latex
\usepackage{physics_style}
```
With:
```latex
\usepackage{psychology_style}
\addbibresource{refs.bib}
```

### Step 2: Update Document Class
Replace:
```latex
\documentclass[a4paper,11pt,twoside,openright]{report}
```
With:
```latex
\documentclass[a4paper,12pt,oneside]{article}
```

### Step 3: Update Bibliography Commands
Replace at the end of document:
```latex
\bibliographystyle{unsrtnat}
\bibliography{refs}
```
With:
```latex
\printbibliography[heading=bibintitle,title={References}]
```

### Step 4: Update Citation Commands
Replace throughout document:
- `\cite{key}` → `\parencite{key}` for parenthetical
- `\citet{key}` → `\textcite{key}` for narrative
- Both still work with `natbib=true` option, but new commands are preferred

### Step 5: Update References
Convert BibTeX entries to biblatex format:
- Check field names (e.g., `journal` is correct, `journaltitle` also works)
- Ensure DOIs are included
- Use proper author formatting
- Check the APA_CITATION_GUIDE.md for examples

### Step 6: Recompile with Biber
Clean auxiliary files and recompile:
```bash
rm -rf out/*
cd src
latexmk -pdf -output-directory=../out main.tex
```

## New Documentation Files

Added comprehensive guides:
1. **APA_CITATION_GUIDE.md** - Complete APA citation reference
2. **QUICK_START_PSYCHOLOGY.md** - Get started in minutes
3. **VSCODE_SETUP.md** - VS Code configuration and tips
4. **This file** - Summary of changes

## Why These Changes?

### Academic Standards
Psychology requires APA 7th edition formatting. The old template couldn't produce correct APA citations or reference lists.

### Discipline-Specific Needs
Psychology students need:
- Statistical reporting (not quantum mechanics)
- Empirical research structure (not physics experiments)
- APA-style tables and figures
- Proper citation management

### Professional Quality
This template produces publication-ready manuscripts that meet:
- Journal submission requirements
- Thesis formatting standards
- Course assignment expectations
- APA Publication Manual (7th ed.) guidelines

## Verification Checklist

To verify the template is working correctly:

- [ ] Citations appear as "Author (Year)" format
- [ ] Reference list is alphabetically sorted
- [ ] Multiple authors handled correctly (& vs. and, et al.)
- [ ] Statistical results formatted properly
- [ ] Tables follow APA style (horizontal lines only)
- [ ] Figures have proper captions
- [ ] Page numbers appear in header
- [ ] Double spacing throughout
- [ ] 1-inch margins on all sides
- [ ] Running head appears in header

## Getting Help

If something isn't working:

1. **Check the guides**: APA_CITATION_GUIDE.md, QUICK_START_PSYCHOLOGY.md
2. **Review examples**: The provided example document shows all features
3. **Check compilation**: Make sure Biber is installed and running
4. **Verify files**: Ensure all files are in correct directories
5. **Look at logs**: Check `out/main.log` for error messages

## Summary

This template is now:
✅ **APA 7th edition compliant** - Perfect citations and formatting
✅ **Psychology-focused** - Relevant examples and structure
✅ **VSCode-optimized** - Works flawlessly with LaTeX Workshop
✅ **Well-documented** - Multiple guides for different needs
✅ **Ready to use** - Start writing immediately

The most critical change is the switch to `biblatex-apa` with Biber, ensuring your citations are perfectly formatted for psychology publications.

---

**Your psychology papers will now meet professional publication standards!** 🎓✨
