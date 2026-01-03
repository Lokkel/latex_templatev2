# APA Compliance Checklist

Use this checklist to ensure your psychology paper meets APA 7th edition requirements.

## ✅ Document Setup

- [ ] Using `article` document class with 12pt font
- [ ] 1-inch (2.54cm) margins on all sides
- [ ] Double-spaced throughout (except tables, figures, references in some cases)
- [ ] Page numbers in top right corner of every page
- [ ] Running head in top left corner (for manuscripts)

## ✅ Title Page

- [ ] Title is centered, bold, in title case
- [ ] Title is concise (no more than 12 words recommended)
- [ ] Author name(s) below title
- [ ] Institutional affiliation below author name(s)
- [ ] Course information (if for a class)
- [ ] Due date (if required)

## ✅ Abstract

- [ ] Starts on page 2 (or page 1 if no separate title page)
- [ ] Labeled "Abstract" (centered, bold)
- [ ] Single paragraph, 150-250 words
- [ ] No indentation on first line
- [ ] Keywords listed at bottom (italicized "Keywords:", then keywords in lowercase)

## ✅ Main Text Structure

- [ ] Sections in proper order: Introduction, Method, Results, Discussion
- [ ] Introduction has no heading (begins immediately after abstract)
- [ ] Method section includes subsections:
  - [ ] Participants
  - [ ] Materials/Apparatus
  - [ ] Procedure
  - [ ] Design/Data Analysis (if applicable)
- [ ] Level 1 headings centered, bold
- [ ] Level 2 headings left-aligned, bold
- [ ] Level 3 headings left-aligned, bold italic

## ✅ Citations and References

### In-Text Citations
- [ ] Author-date format used throughout
- [ ] Narrative citations: Author (Year)
- [ ] Parenthetical citations: (Author, Year)
- [ ] Multiple authors: use "and" in narrative, "&" in parenthetical
- [ ] Three or more authors: First Author et al. (Year)
- [ ] Multiple sources separated by semicolons in alphabetical order
- [ ] Page numbers included for direct quotes: (Author, Year, p. 23)

### Reference List
- [ ] Starts on new page
- [ ] Labeled "References" (centered, bold)
- [ ] Entries in alphabetical order by first author's last name
- [ ] Hanging indent (first line flush left, subsequent lines indented)
- [ ] Double-spaced
- [ ] DOIs included for all sources that have them
- [ ] All in-text citations appear in reference list
- [ ] All reference list entries are cited in text

### Reference Format Examples
- [ ] Journal articles include: Author, date, title, journal, volume, pages, DOI
- [ ] Books include: Author, date, title (italicized), publisher
- [ ] Edited books include: Editor (Ed.), date, title (italicized), publisher
- [ ] Chapters include: Author, date, chapter title, In Editor (Ed.), book title, pages, publisher
- [ ] Websites include: Author/organization, date, title, URL

## ✅ Tables

- [ ] Each table on separate page (or embedded if allowed)
- [ ] Numbered consecutively (Table 1, Table 2, etc.)
- [ ] Table number in bold above table
- [ ] Title in italics below table number
- [ ] Only horizontal lines (no vertical lines)
- [ ] Uses `\toprule`, `\midrule`, `\bottomrule` from booktabs package
- [ ] Column headers are clear and properly formatted
- [ ] Notes below table (if needed): General note, Specific note, Probability note

## ✅ Figures

- [ ] Each figure on separate page (or embedded if allowed)
- [ ] Numbered consecutively (Figure 1, Figure 2, etc.)
- [ ] Figure number in bold below figure
- [ ] Caption in italics below figure number
- [ ] High quality and legible
- [ ] Referred to in text (e.g., "see Figure 1")
- [ ] Copyright permission obtained (if reproducing others' work)

## ✅ Statistical Reporting

- [ ] Statistical symbols italicized (p, M, SD, t, F, r, etc.)
- [ ] Degrees of freedom included in parentheses: t(58)
- [ ] Exact p-values reported (p = .042) unless p < .001
- [ ] Effect sizes reported (Cohen's d, η², r, etc.)
- [ ] Sample sizes reported (n = 30 or N = 60)
- [ ] Descriptive statistics included (M, SD, or ranges)
- [ ] Confidence intervals reported (when appropriate)

### Statistical Format Examples
- [ ] t-test: t(58) = 3.45, p = .001, d = 0.65
- [ ] ANOVA: F(2, 57) = 12.45, p < .001, η²ₚ = .30
- [ ] Correlation: r(58) = .34, p = .009
- [ ] Chi-square: χ²(2, N = 150) = 8.23, p = .016

## ✅ Numbers and Units

- [ ] Numbers below 10 spelled out, unless:
  - [ ] Exact measurements (5 cm, 3 years)
  - [ ] Statistical results (M = 2.5)
  - [ ] Scores and ratings (scored 7 out of 10)
- [ ] Numbers 10 and above use numerals
- [ ] Sentences never start with numerals (spell out)
- [ ] Decimal numbers less than 1 have leading zero (0.23) unless cannot exceed 1 (p values, correlations: p = .045, r = .78)
- [ ] Percentages use % symbol (not "percent")
- [ ] Use metric units when possible

## ✅ Writing Style

- [ ] Past tense for describing methods and results
- [ ] Present tense for discussing established findings and conclusions
- [ ] Active voice used when appropriate (not exclusively passive)
- [ ] Person-first language (e.g., "people with schizophrenia" not "schizophrenics")
- [ ] Gender-neutral language (they/them for singular, or rephrase)
- [ ] No contractions (write "do not" not "don't")
- [ ] Formal, objective tone throughout
- [ ] No colloquial expressions
- [ ] Clear and concise sentences (avoid wordiness)

## ✅ LaTeX-Specific Checks

- [ ] Using `\textcite{}` for narrative citations
- [ ] Using `\parencite{}` for parenthetical citations
- [ ] Bibliography compiled with Biber (not BibTeX)
- [ ] No compilation errors in log
- [ ] All references resolve (no [?] in citations)
- [ ] Cross-references work (tables, figures, sections)
- [ ] PDF displays correctly

## ✅ Final Review

- [ ] Spell-checked entire document
- [ ] Grammar-checked entire document
- [ ] All names spelled correctly (authors, researchers)
- [ ] All numbers double-checked for accuracy
- [ ] Institutional review board (IRB) approval mentioned (if applicable)
- [ ] Conflict of interest statement (if required)
- [ ] Funding sources acknowledged (if applicable)
- [ ] Author note included (if required)

## ✅ Submission Requirements (if applicable)

- [ ] Meets word count requirements
- [ ] File format correct (usually PDF)
- [ ] File named appropriately
- [ ] Submitted to correct location/platform
- [ ] Meets course/journal specific requirements
- [ ] Supplementary materials included (if any)

## Quick Reference: APA Headings

**Level 1**: Centered, Bold, Title Case
```latex
\section{Method}
```

**Level 2**: Left-aligned, Bold, Title Case
```latex
\subsection{Participants}
```

**Level 3**: Left-aligned, Bold Italic, Title Case
```latex
\subsubsection{Inclusion Criteria}
```

**Level 4**: Indented, Bold, Title Case, Period
```latex
\paragraph{Adults.}
```

**Level 5**: Indented, Bold Italic, Title Case, Period
```latex
\subparagraph{Age Range.}
```

## Common APA Mistakes to Avoid

❌ Using "significant" colloquially (only for statistical significance)
❌ Writing p < .05 (give exact p-values when p ≥ .001)
❌ Starting sentences with numerals
❌ Using first person excessively ("I think", "We feel")
❌ Missing spaces in citations: (Smith,2020) should be (Smith, 2020)
❌ Incorrect ampersand usage: "Smith and Jones" in text, "Smith & Jones" in parentheses
❌ Forgetting "et al." for 3+ authors
❌ Using "bibliography" instead of "references"
❌ Including citations in reference list that aren't in the text
❌ Missing DOIs when available

## Resources for Additional Guidance

- [APA Style Website](https://apastyle.apa.org/)
- [Purdue OWL APA Guide](https://owl.purdue.edu/owl/research_and_citation/apa_style/apa_formatting_and_style_guide/general_format.html)
- Publication Manual of the American Psychological Association (7th ed.)
- Your institution's writing center
- This template's documentation:
  - APA_CITATION_GUIDE.md
  - QUICK_START_PSYCHOLOGY.md
  - VSCODE_SETUP.md

---

**Print this checklist and check each item before submitting your paper!** ✓

Good luck with your psychology paper! 📝🎓
