# LaTeX Template Configuration

This file contains template-specific information and setup instructions for customizing this physics LaTeX template.

## 📋 Quick Start Checklist

When creating a new project from this template:

### 1. Document Setup
- [ ] Update `src/main.tex` metadata:
  - [ ] Change document title
  - [ ] Update author name and affiliation
  - [ ] Set date or use `\today`
  - [ ] Choose language: `\selectlanguage{english}` or `\selectlanguage{ngerman}`

### 2. Content Organization
- [ ] Review example sections in `src/sections/`
- [ ] Keep relevant examples, remove others
- [ ] Create new section files for your content
- [ ] Update `\input{}` statements in `main.tex`

### 3. Bibliography
- [ ] Add your references to `src/refs.bib`
- [ ] Choose citation style in `main.tex`: `plainnat`, `unsrtnat`, `abbrvnat`
- [ ] Remove example bibliography entries if not needed

### 4. Resources
- [ ] Add your figures to `src/figures/`
- [ ] Add your code files to `src/code/`
- [ ] Update `\graphicspath{}` if using subdirectories

### 5. Style Customization
- [ ] Review `src/physics_style.sty`
- [ ] Add any additional packages you need
- [ ] Customize colors, fonts, or layout if desired
- [ ] Define custom commands for your notation

### 6. Testing
- [ ] Compile the document (see [COMPILATION_GUIDE.md](COMPILATION_GUIDE.md))
- [ ] Check PDF output in `out/main.pdf`
- [ ] Verify all figures and tables render correctly
- [ ] Test bibliography citations

### 7. Cleanup
- [ ] Remove example sections you don't need
- [ ] Delete `main_old.tex` backup file
- [ ] Optionally remove old style files: `style.sty`, `detektor_style.sty`
- [ ] Update main README.md with your project information
- [ ] Delete this `TEMPLATE_CONFIG.md` file

## 🎯 Common Customizations

### Changing Document Class
In `main.tex`, modify the document class:
```latex
% For articles/papers (no chapters)
\documentclass[a4paper,11pt]{article}

% For reports (current - has chapters)
\documentclass[a4paper,11pt,twoside,openright]{report}

% For books/theses
\documentclass[a4paper,11pt,twoside]{book}
```

### Adjusting Page Margins
In `main.tex`, modify geometry:
```latex
\usepackage[
    a4paper,
    hmargin={3cm, 3cm},      % Left and right margins
    vmargin={3cm, 3cm}       % Top and bottom margins
]{geometry}
```

### Language Settings
Switch between English and German:
```latex
% In main.tex, after loading physics_style
\selectlanguage{english}  % or ngerman for German
```

### Custom Commands
Add to `physics_style.sty` or directly in `main.tex`:
```latex
% Example: Custom notation
\newcommand{\expect}[1]{\langle #1 \rangle}
\newcommand{\Hamiltonian}{\mathcal{H}}
```

### Bibliography Style
In `main.tex`, before `\bibliography{refs}`:
```latex
\bibliographystyle{plainnat}   % Plain style
\bibliographystyle{unsrtnat}   % Unsorted (by citation)
\bibliographystyle{abbrvnat}   % Abbreviated names
```

### Section Numbering
Control section depth:
```latex
\setcounter{secnumdepth}{3}  % Number up to subsubsection
\setcounter{tocdepth}{2}      % Show in TOC up to subsection
```

## 📚 Template Features Reference

### What's Included
- **8 example sections** demonstrating all major features
- **100+ useful packages** for physics documents
- **Custom mathematical commands** for common notation
- **Professional styling** with modern LaTeX practices
- **Code listings** with syntax highlighting
- **TikZ/PGFPlots examples** for figures
- **Quantum mechanics notation** (braket, operators)
- **SI units integration** with siunitx
- **Smart cross-referencing** with cleveref

### Documentation Files
- `README.md` - Main documentation and overview
- `PACKAGES.md` - Complete package reference
- `COMPILATION_GUIDE.md` - How to compile the document
- `MIGRATION.md` - Upgrading from old style files
- `TEMPLATE_CONFIG.md` - This file

## 🔧 Troubleshooting

### Common Issues

**Q: Compilation fails with "File not found"**
- Ensure you're in the `src/` directory
- Check that all `\input{}` paths are correct
- Verify `physics_style.sty` is in the same directory as `main.tex`

**Q: Bibliography not appearing**
- Run bibtex after first pdflatex pass
- Check `refs.bib` for syntax errors
- Ensure you have `\cite{}` commands in your text

**Q: Figures not showing**
- Check file paths in `\includegraphics{}`
- Verify images exist in `figures/` directory
- Try using full paths or check `\graphicspath{}`

**Q: Package conflicts or errors**
- Check package versions with `texdoc <package>`
- Update TeX distribution if very old
- Comment out conflicting packages in `physics_style.sty`

## 💡 Tips for Physics Documents

### Equation Numbering
```latex
% Numbered equation
\begin{equation}
    E = mc^2
    \label{eq:einstein}
\end{equation}

% Unnumbered equation
\begin{equation*}
    F = ma
\end{equation*}
```

### Figure Best Practices
- Use vector formats (PDF, SVG) when possible
- Keep figures in `figures/` subdirectories by chapter
- Use descriptive filenames
- Always add labels and captions

### Citation Style
- Use `\citep{}` for parenthetical citations
- Use `\citet{}` for textual citations
- Add page numbers: `\citep[p.~15]{key}`

### Cross-References
- Use `\cref{}` instead of `\ref{}` for automatic prefixes
- Use descriptive labels: `eq:schrodinger`, `fig:spectrum`, `tab:results`

## 🎓 Academic Writing Tips

1. **Structure first**: Outline your document in section files before writing
2. **One sentence per line**: Makes version control diffs clearer
3. **Meaningful labels**: Use descriptive references for easy navigation
4. **Consistent notation**: Define symbols clearly in an early section
5. **Version control**: Use Git to track changes
6. **Regular compilation**: Build frequently to catch errors early
7. **Backup often**: Keep copies of your work

## 📞 Getting Help

If you need assistance:
1. Check the [PACKAGES.md](PACKAGES.md) documentation
2. Review example sections in `src/sections/`
3. Consult [COMPILATION_GUIDE.md](COMPILATION_GUIDE.md) for build issues
4. Search TeX StackExchange for specific problems
5. Check package documentation: `texdoc <package-name>`

## 🎉 You're Ready!

Once you've completed the checklist above, you're ready to start writing your physics document. Remember:
- The template provides examples, not requirements
- Customize freely to match your needs
- Remove what you don't use
- Add packages as needed
- Focus on your content!

**Happy writing!** 📝✨
