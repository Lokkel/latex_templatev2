# APA Citation Guide for Psychology Students

This guide explains how to use APA 7th edition citations in this LaTeX template.

## Quick Reference

### In-Text Citations

#### Narrative Citations (Author as Part of Sentence)
Use `\textcite{}` when the author's name is part of your sentence:

```latex
\textcite{bandura1977self} argued that self-efficacy is crucial for behavior change.
```
Output: **Bandura (1977) argued that self-efficacy is crucial for behavior change.**

#### Parenthetical Citations (Author in Parentheses)
Use `\parencite{}` when citing at the end of a sentence:

```latex
Self-efficacy plays a crucial role in behavior change \parencite{bandura1977self}.
```
Output: **Self-efficacy plays a crucial role in behavior change (Bandura, 1977).**

#### Multiple Authors

**Two Authors**: Both names appear every time
```latex
\textcite{kahneman1979prospect} demonstrated prospect theory.
```
Output: **Kahneman and Tversky (1979) demonstrated prospect theory.**

**Three or More Authors**: Only first author's name with "et al."
```latex
Recent findings support this view \parencite{open2015estimating}.
```
Output: **Recent findings support this view (Open Science Collaboration, 2015).**

#### Multiple Sources
Separate multiple citations with commas (biblatex-apa handles the rest):

```latex
Several theories support this view \parencite{bandura1977self,kahneman1979prospect,cohen1992power}.
```
Output: **Several theories support this view (Bandura, 1977; Cohen, 1992; Kahneman & Tversky, 1979).**

Note: APA automatically alphabetizes and adds semicolons!

#### Page Numbers or Specific Locations
```latex
\textcite[p.~42]{myers2018psychology} noted that memory is reconstructive.
Research supports this claim \parencite[pp.~15--20]{dweck2013selftheories}.
```
Output: 
- **Myers and DeWall (2018, p. 42) noted that memory is reconstructive.**
- **Research supports this claim (Dweck, 2013, pp. 15–20).**

### Reference List

The reference list is automatically generated and formatted in APA style. Simply add:

```latex
\printbibliography[heading=bibintitle,title={References}]
```

At the end of your document (already included in `main.tex`).

## Common Reference Types

### Journal Article
```bibtex
@article{bandura1977self,
  title = {Self-efficacy: Toward a unifying theory of behavioral change},
  author = {Bandura, Albert},
  year = {1977},
  journal = {Psychological Review},
  volume = {84},
  number = {2},
  pages = {191--215},
  doi = {10.1037/0033-295X.84.2.191}
}
```

### Book
```bibtex
@book{myers2018psychology,
  title = {Psychology},
  author = {Myers, David G. and DeWall, C. Nathan},
  year = {2018},
  edition = {12},
  publisher = {Worth Publishers},
  address = {New York, NY}
}
```

### Book Chapter
```bibtex
@incollection{dweck2013selftheories,
  title = {Self-theories: Their role in motivation, personality, and development},
  author = {Dweck, Carol S.},
  year = {2013},
  booktitle = {Essays in social psychology},
  editor = {Baumeister, Roy F.},
  publisher = {Psychology Press},
  address = {New York, NY},
  pages = {31--42}
}
```

### Dissertation/Thesis
```bibtex
@phdthesis{smith2019cognitive,
  title = {Cognitive flexibility in decision making: A developmental perspective},
  author = {Smith, Jennifer A.},
  year = {2019},
  school = {Stanford University},
  address = {Stanford, CA}
}
```

### Website/Online Resource
```bibtex
@misc{apa2020publication,
  title = {Publication manual of the {American Psychological Association}},
  author = {{American Psychological Association}},
  year = {2020},
  edition = {7},
  publisher = {American Psychological Association},
  address = {Washington, DC},
  url = {https://apastyle.apa.org},
  urldate = {2024-01-15}
}
```

## Special Cases

### Group Authors
Use double braces for organizational authors:
```bibtex
author = {{American Psychological Association}}
```

### No Author
Use the title in place of the author:
```bibtex
@misc{noauthor2020title,
  title = {Understanding memory},
  year = {2020},
  ...
}
```

### Secondary Sources
If you read about Smith's work in Jones's book:
```latex
Smith's theory (as cited in \textcite{jones2020}) suggests...
```

Only Jones (2020) appears in your reference list.

## Compilation Notes

**Important**: This template uses **Biber** (not BibTeX) for APA compliance.

### Compilation Sequence
1. `pdflatex main.tex` (first pass)
2. `biber main` (process bibliography)
3. `pdflatex main.tex` (second pass - integrate citations)
4. `pdflatex main.tex` (third pass - resolve references)

### VS Code
The LaTeX Workshop extension is pre-configured. Just press `Ctrl+Alt+B`!

### Command Line (Using latexmk - Recommended)
```bash
cd src
latexmk -pdf -output-directory=../out main.tex
```

This automatically runs all necessary passes.

## Troubleshooting

### Citations showing as "?"
- Make sure you've run `biber` (not `bibtex`)
- Check that `\addbibresource{refs.bib}` is in your preamble
- Verify your citation keys match those in refs.bib

### References not in APA format
- Confirm `style=apa` in `psychology_style.sty`
- Update to latest biblatex-apa: `tlmgr update biblatex-apa`

### Compilation errors
- Check refs.bib for syntax errors (missing commas, unmatched braces)
- Ensure all required fields are present for each entry type
- Look at `out/main.log` for detailed error messages

## Resources

- [APA Style Guide](https://apastyle.apa.org/)
- [biblatex-apa documentation](http://mirrors.ctan.org/macros/latex/contrib/biblatex-contrib/biblatex-apa/biblatex-apa.pdf)
- [Purdue OWL APA Guide](https://owl.purdue.edu/owl/research_and_citation/apa_style/apa_formatting_and_style_guide/general_format.html)

## Exporting from Reference Managers

### Zotero (Recommended)
1. Install "Better BibTeX" plugin
2. Right-click your collection → Export Collection
3. Choose "Better BibLaTeX" format
4. Save as `refs.bib`

### Mendeley
1. File → Export → BibTeX
2. Save as `refs.bib`

### EndNote
1. File → Export
2. Choose BibTeX format
3. Save as `refs.bib`

**Note**: Always check exported entries for completeness and correct any formatting issues.
