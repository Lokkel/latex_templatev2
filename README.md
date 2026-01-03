# LaTeX Template for Psychology Students 📚

A comprehensive and professionally formatted LaTeX template designed specifically for psychology students writing academic papers, research reports, and theses in VS Code. This template provides **full APA 7th edition compliance** for citations and formatting, ensuring your work meets publication standards from the start.

> **⚠️ Important**: This template uses **Biber** (not BibTeX) for perfect APA 7th edition citations. Everything is pre-configured in VS Code - just press Ctrl+Alt+B to compile!

## 📋 Table of Contents

- [Key Features](#-key-features)
- [File Structure](#️-organized-file-structure)
- [Quick Start](#-quick-start)
- [Compilation](#-compilation)
- [How to Use](#-how-to-use-this-template)
- [Documentation](#-documentation)
- [APA Resources](#-essential-apa-resources)
- [Tips for Psychology Papers](#-tips-for-psychology-papers)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Key Features

### 📖 Full APA 7th Edition Compliance
- **Perfect APA citations**: Uses `biblatex-apa` for accurate in-text citations and reference lists
- **Proper formatting**: Double-spacing, 1-inch margins, running heads, and section headers following APA guidelines
- **Automated bibliography**: Biber backend ensures correct alphabetization and formatting
- **Both citation styles**: Supports narrative citations with `\textcite{}` and parenthetical citations with `\parencite{}`

### 📊 Psychology Research Features
- **Statistical reporting**: Custom commands for APA-style statistics (`\stat{}`, `\MSD{}`, `\CI{}`)
- **Research structure**: Pre-configured sections for Introduction, Method, Results, Discussion
- **Professional tables**: APA-style tables using `booktabs` package
- **Conceptual diagrams**: TikZ support for path diagrams and conceptual models
- **Code listings**: Syntax highlighting for R, Python, SPSS, and other statistical software

### 🎓 Example Document Included
The template includes a comprehensive example document demonstrating:
- APA-style citations (narrative and parenthetical)
- Literature review structure
- Method section (participants, materials, procedure, design)
- Results section with tables, figures, and statistical reporting
- Discussion section with interpretation and implications
- Reference list formatted in APA style

### 🗂️ Organized File Structure
```
├── src/                          # Source files
│   ├── main.tex                 # Main document
│   ├── psychology_style.sty     # APA-compliant psychology style package
│   ├── refs.bib                 # Bibliography file (APA format)
│   ├── sections/                # Document sections (modular)
│   │   ├── 01_introduction.tex  # Introduction with literature review
│   │   ├── 02_method.tex        # Method section
│   │   ├── 03_results.tex       # Results with statistics
│   │   └── 04_discussion.tex    # Discussion and implications
│   ├── figures/                 # Images and diagrams
│   └── code/                    # Code examples (R, Python, SPSS)
├── out/                         # Compiled output (PDF, aux files)
├── .vscode/                     # VS Code LaTeX Workshop settings
│   └── settings.json            # Optimized for Biber + APA
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- **LaTeX distribution**: TeX Live (2020+), MiKTeX, or MacTeX
- **VS Code** with LaTeX Workshop extension (strongly recommended)
- **Biber**: Usually included with TeX distributions (required for APA citations)
- **Git**: For cloning the repository

### Installation

#### Option 1: Use this Template (Recommended)
1. Click the **"Use this template"** button at the top of this repository
2. Choose **"Create a new repository"**
3. Name your new repository (e.g., "my-psychology-thesis")
4. Clone your new repository locally
5. Open in VS Code and start editing `src/main.tex`

#### Option 2: Clone Directly
```bash
git clone https://github.com/Lokkel/latex_templatev2.git my-psychology-paper
cd my-psychology-paper
rm -rf .git
git init
git add .
git commit -m "Initial commit from psychology template"
```

## 📝 Compilation

### Using VS Code (Recommended - Fully Configured!)
The template includes optimized VS Code settings for APA psychology papers:
1. Open `src/main.tex` in VS Code
2. Press `Ctrl+Alt+B` (Windows/Linux) or `Cmd+Option+B` (Mac)
3. LaTeX Workshop will automatically:
   - Compile with `pdflatex`
   - Run `biber` for APA bibliography
   - Recompile to integrate citations
4. The PDF will appear in the `out/` directory
5. Press `Ctrl+Alt+V` to view the PDF

**Important**: The template uses **Biber** (not BibTeX) for APA 7th edition compliance. VS Code settings are pre-configured correctly.

### Using Command Line
```bash
cd src

# Using latexmk (recommended - handles everything automatically)
latexmk -pdf -output-directory=../out main.tex

# Manual compilation with Biber
pdflatex -output-directory=../out main.tex
biber ../out/main
pdflatex -output-directory=../out main.tex
pdflatex -output-directory=../out main.tex
```

## 📖 How to Use This Template

### APA Citation Examples

The template provides full APA 7th edition citation support:

#### Narrative Citations (author as part of sentence)
```latex
\textcite{bandura1977self} demonstrated that self-efficacy plays a crucial role.
```
Output: Bandura (1977) demonstrated that self-efficacy plays a crucial role.

#### Parenthetical Citations (author in parentheses)
```latex
Self-efficacy is crucial for behavior change \parencite{bandura1977self}.
```
Output: Self-efficacy is crucial for behavior change (Bandura, 1977).

#### Multiple Sources
```latex
Several theories support this view \parencite{bandura1977self,kahneman1979prospect}.
```
Output: Several theories support this view (Bandura, 1977; Kahneman & Tversky, 1979).

### Statistical Reporting Commands

The template includes custom commands for APA-style statistical reporting:

```latex
% t-test result
\stat{t}{58}{3.45}{< .001}
% Output: t(58) = 3.45, p < .001

% Mean and standard deviation
\MSD{25.3}{4.2}
% Output: M = 25.3, SD = 4.2

% Confidence interval
\CI{95}{2.3}{4.7}
% Output: 95% CI [2.3, 4.7]
```

### Creating APA-Style Tables

```latex
\begin{table}[h]
\centering
\caption{Descriptive Statistics by Condition}
\label{tab:descriptives}
\begin{tabular}{@{}lcccc@{}}
\toprule
\textbf{Measure} & \multicolumn{2}{c}{\textbf{Experimental}} & \multicolumn{2}{c}{\textbf{Control}} \\
\cmidrule(lr){2-3} \cmidrule(lr){4-5}
 & \textit{M} & \textit{SD} & \textit{M} & \textit{SD} \\
\midrule
Score  & 45.3 & 8.2 & 44.8 & 7.9 \\
\bottomrule
\end{tabular}
\end{table}
```

### Document Structure for Psychology Papers

The template follows APA structure:
1. **Title Page**: Author, affiliation, running head
2. **Abstract**: 150-250 words with keywords
3. **Introduction**: Literature review, research questions, hypotheses
4. **Method**: Participants, materials, procedure, design
5. **Results**: Descriptive statistics, inferential statistics, figures/tables
6. **Discussion**: Interpretation, implications, limitations, future directions
7. **References**: Automatically formatted in APA style

## 🎯 Getting Started with Your Paper

1. **Review the example document**: Compile `main.tex` to see all features in action
2. **Replace example content**: 
   - Edit `src/main.tex` to update title, author, abstract
   - Modify sections in `src/sections/` with your content
3. **Add your references**: 
   - Update `refs.bib` with your bibliography
   - Export from Zotero, Mendeley, or other reference managers
4. **Compile and view**: 
   - Use VS Code's LaTeX Workshop for easy compilation
   - Check that APA citations are formatted correctly

## 🔧 Customization

### Modifying the Style
Edit `src/psychology_style.sty` to:
- Adjust line spacing (change `\doublespacing` to `\onehalfspacing` for drafts)
- Add custom statistical commands
- Modify section heading formats
- Customize table and figure styles

### Switching Line Spacing
APA manuscripts require double-spacing, but you may prefer single or 1.5 spacing for drafts:
```latex
% In psychology_style.sty, change:
\doublespacing    % to
\onehalfspacing   % or
\singlespacing
```

## 📚 Documentation

This template includes comprehensive documentation:

- **[QUICK_START_PSYCHOLOGY.md](QUICK_START_PSYCHOLOGY.md)** - Get started in 5 minutes ⚡
- **[APA_CITATION_GUIDE.md](APA_CITATION_GUIDE.md)** - Complete guide to APA 7th edition citations 📖
- **[APA_CHECKLIST.md](APA_CHECKLIST.md)** - Comprehensive checklist before submission ✓
- **[VSCODE_SETUP.md](VSCODE_SETUP.md)** - VS Code configuration and productivity tips 💻
- **[CHANGELOG_PSYCHOLOGY.md](CHANGELOG_PSYCHOLOGY.md)** - What changed from physics template 📝

**New to LaTeX?** Start with [QUICK_START_PSYCHOLOGY.md](QUICK_START_PSYCHOLOGY.md)!

**Submitting soon?** Use [APA_CHECKLIST.md](APA_CHECKLIST.md) to verify everything is correct!

## 📚 Essential APA Resources

### Official APA Guidelines
- [APA Style Website](https://apastyle.apa.org/)
- Publication Manual of the APA (7th edition)
- [APA Style Blog](https://apastyle.apa.org/blog)

### Package Documentation
For detailed documentation on included packages:
- **biblatex-apa**: `texdoc biblatex-apa` - Full APA 7th edition citation guide
- **amsmath**: `texdoc amsmath` - Mathematical notation
- **booktabs**: `texdoc booktabs` - Professional tables
- **tikz**: `texdoc tikz` - Diagrams and figures
- **siunitx**: `texdoc siunitx` - Number formatting

### Exporting References
You can export APA-formatted references from:
- **Zotero**: File → Export → Better BibTeX (install Better BibTeX plugin first)
- **Mendeley**: File → Export → BibTeX
- **EndNote**: File → Export → BibTeX
- **Google Scholar**: Click "Cite" → BibTeX

**Important**: After importing, verify that the entries follow biblatex format (not traditional BibTeX).

## 💡 Tips for Psychology Papers

### Writing Guidelines
- **Use past tense** for your method and results
- **Use present tense** for established findings and conclusions
- **Be specific**: Report exact p-values (e.g., p = .042, not p < .05) unless p < .001
- **Report effect sizes**: Always include effect sizes (Cohen's d, η², r) with significance tests
- **Avoid bias**: Use person-first language and avoid stereotypes

### Statistical Reporting Checklist
For each statistical test, report:
- [ ] Test statistic with degrees of freedom
- [ ] Exact p-value (or p < .001)
- [ ] Effect size
- [ ] Confidence intervals (when appropriate)
- [ ] Descriptive statistics (M, SD, n)

### Common APA Mistakes to Avoid
- ❌ Using "significant" colloquially (only use for statistical significance)
- ❌ Starting sentences with numbers (spell them out: "Twenty participants...")
- ❌ Inconsistent decimal places (use 2 for statistics, more for exact values)
- ❌ Missing spaces in citations ("(Smith,2020)" should be "(Smith, 2020)")
- ❌ Using "bibliography" instead of "references"

## 🆘 Troubleshooting

### Citations not appearing?
1. Make sure you're using `biber` (not `bibtex`)
2. Check that `\addbibresource{refs.bib}` is in your preamble
3. Verify your .bib file has no syntax errors
4. Delete auxiliary files in `out/` and recompile

### Compilation fails?
1. Check the LaTeX log in `out/main.log` for specific errors
2. Ensure you have a recent TeX distribution (2020+)
3. Install missing packages: `tlmgr install biblatex-apa biber`
4. Try compiling from command line to see detailed errors

### APA format not correct?
1. Verify you're using `biblatex-apa` (not `natbib`)
2. Check the `style=apa` option in `psychology_style.sty`
3. Ensure your .bib entries use proper biblatex field names
4. Consult `texdoc biblatex-apa` for field requirements

## 🤝 Contributing

Suggestions and improvements are welcome! Feel free to submit issues or pull requests to enhance this template for the psychology community.

## 📄 License

This template is available under the MIT License. Use it freely for your academic work!

---

**Perfect for psychology students writing:**
- Research papers and manuscripts
- Lab reports and case studies  
- Literature reviews
- Honors theses and dissertations
- Conference submissions
- Course assignments

**Fully compatible with:**
- ✅ VS Code + LaTeX Workshop
- ✅ Overleaf (upload the template)
- ✅ TeXstudio, TeXmaker, and other LaTeX editors
- ✅ All major operating systems (Windows, macOS, Linux)

**Start writing your APA-perfect psychology paper today!** 📝✨




to run:
cd /Users/milan/PycharmProjects/latex_templatev2/src

rm -rf ../out/main.* 

latexmk -pdf -output-directory=../out main.tex

