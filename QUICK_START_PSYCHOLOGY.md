# Quick Start Guide for Psychology Students

This guide will help you start writing your psychology paper in LaTeX with APA 7th edition formatting in just a few minutes!

## Step 1: Install Required Software (One-Time Setup)

### LaTeX Distribution
Install one of these (includes all necessary packages):
- **Windows**: [MiKTeX](https://miktex.org/download) or [TeX Live](https://tug.org/texlive/)
- **macOS**: [MacTeX](https://tug.org/mactex/mactex-download.html)
- **Linux**: `sudo apt-get install texlive-full` (Ubuntu/Debian)

### VS Code + LaTeX Workshop
1. Download and install [Visual Studio Code](https://code.visualstudio.com/)
2. Open VS Code
3. Go to Extensions (Ctrl+Shift+X or Cmd+Shift+X)
4. Search for "LaTeX Workshop" by James Yu
5. Click Install

That's it! The template includes pre-configured settings.

## Step 2: Get the Template

### Option A: Use as Template (Recommended)
1. Click the green "Use this template" button on GitHub
2. Create your new repository
3. Clone your repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
   cd YOUR-REPO-NAME
   ```

### Option B: Direct Download
1. Click "Code" → "Download ZIP"
2. Extract to your desired location
3. Open the folder in VS Code

## Step 3: Open and Compile

1. **Open VS Code** in the template folder
2. **Navigate** to `src/main.tex`
3. **Compile**: Press `Ctrl+Alt+B` (Windows/Linux) or `Cmd+Option+B` (macOS)
4. **View PDF**: Press `Ctrl+Alt+V` (Windows/Linux) or `Cmd+Option+V` (macOS)

The PDF will appear in the `out/` folder!

## Step 4: Customize for Your Paper

### Update Document Metadata
Open `src/main.tex` and edit:

```latex
\title{Your Paper Title Here}
\author{Your Name\\
        Department of Psychology\\
        Your University}
\date{\today}

% Set your running head (appears in header)
\runninghead{Short Running Title}
```

### Update the Abstract
Replace the example abstract with your own (150-250 words):

```latex
\begin{abstract}
Your abstract text here...

\keywords{keyword1, keyword2, keyword3, keyword4}
\end{abstract}
```

## Step 5: Write Your Content

The template uses separate files for each section. Edit these files in `src/sections/`:

- `01_introduction.tex` - Introduction and literature review
- `02_method.tex` - Participants, materials, procedure, design
- `03_results.tex` - Statistical findings, tables, figures
- `04_discussion.tex` - Interpretation, implications, limitations

### Example: Edit Introduction
1. Open `src/sections/01_introduction.tex`
2. Replace example content with your literature review
3. Add citations using `\parencite{}` or `\textcite{}`
4. Save and recompile (Ctrl+Alt+B)

## Step 6: Add Your References

### Export from Your Reference Manager

**Zotero** (Recommended):
1. Install "Better BibTeX" add-on
2. Select your references
3. Right-click → Export → Better BibLaTeX
4. Save as `refs.bib` in the `src/` folder

**Mendeley**:
1. File → Export → BibTeX
2. Save as `refs.bib` in the `src/` folder

### Manual Entry
Edit `src/refs.bib` and add entries like:

```bibtex
@article{author2024title,
  title = {Article Title},
  author = {Author, First M.},
  year = {2024},
  journal = {Journal Name},
  volume = {10},
  number = {2},
  pages = {123--145},
  doi = {10.xxxx/xxxxxx}
}
```

See `APA_CITATION_GUIDE.md` for more reference types.

## Step 7: Add Citations

### In Your Text
```latex
% Narrative citation (author as part of sentence)
\textcite{bandura1977self} proposed that...

% Parenthetical citation (at end of sentence)
Research shows this effect \parencite{myers2018psychology}.

% Multiple sources
Several studies support this \parencite{bandura1977self,cohen1992power}.
```

### Compile
Press `Ctrl+Alt+B` to recompile. Citations will appear in proper APA format!

## Step 8: Add Tables and Figures

### APA-Style Table
```latex
\begin{table}[h]
\centering
\caption{Descriptive Statistics by Group}
\label{tab:descriptives}
\begin{tabular}{@{}lcc@{}}
\toprule
\textbf{Variable} & \textbf{Group A} & \textbf{Group B} \\
\midrule
Mean Score & 45.3 & 42.1 \\
SD & 8.2 & 7.5 \\
\bottomrule
\end{tabular}
\end{table}
```

Reference it: `Table~\ref{tab:descriptives} shows...`

### Figure
```latex
\begin{figure}[h]
\centering
\includegraphics[width=0.7\textwidth]{myimage.png}
\caption{Your caption here describing the figure.}
\label{fig:myimage}
\end{figure}
```

Place images in `src/figures/` folder.

## Step 9: Report Statistics (APA Style)

Use the built-in commands:

```latex
% t-test result
The groups differed significantly, \stat{t}{58}{3.45}{< .001}.

% Descriptive statistics
Participants' mean age was \MSD{22.5}{3.2} years.

% Confidence interval
The effect was significant, \CI{95}{2.3}{4.7}.

% Full example
Analysis revealed a significant effect of condition, 
\stat{F}{2, 57}{12.45}{< .001}, $\eta_p^2 = .30$.
```

## Common Tasks

### Change Line Spacing
For drafts, you might want 1.5 spacing instead of double:

1. Open `src/psychology_style.sty`
2. Find the line: `\doublespacing`
3. Change to: `\onehalfspacing`
4. Recompile

### Add a New Section
1. Create new file: `src/sections/05_newsection.tex`
2. Add content to the new file
3. In `main.tex`, add: `\input{sections/05_newsection}`
4. Recompile

### Check Your Work
- ✅ Title page with title, author, affiliation
- ✅ Abstract (150-250 words) with keywords
- ✅ Proper APA in-text citations
- ✅ Reference list (auto-generated, starts on new page)
- ✅ Tables and figures with captions and labels
- ✅ Statistical results reported with effect sizes
- ✅ Page numbers in header

## Troubleshooting

### Citations show "?" instead of author names
**Solution**: You need to run Biber. The template does this automatically in VS Code. If compiling manually:
```bash
cd src
pdflatex -output-directory=../out main.tex
biber ../out/main
pdflatex -output-directory=../out main.tex
pdflatex -output-directory=../out main.tex
```

### LaTeX Workshop not compiling
**Solution**: 
1. Check the LaTeX Workshop output panel (View → Output → LaTeX Workshop)
2. Look for error messages
3. Common issues:
   - Missing packages: Install via your LaTeX distribution's package manager
   - Syntax errors: Check the error line number and fix
   - Missing Biber: Install via your LaTeX distribution

### References not in APA format
**Solution**: Make sure you're using `biblatex-apa` (not `natbib`). This is already configured in the template.

### Need Help?
- Check `APA_CITATION_GUIDE.md` for citation help
- See the example document for more examples
- Consult the [APA Style Guide](https://apastyle.apa.org/)
- Review LaTeX error logs in `out/main.log`

## Next Steps

1. **Explore the Example**: Compile and read through the example document to see all features
2. **Customize Sections**: Replace example content with your own research
3. **Add References**: Import from your reference manager
4. **Write Iteratively**: Compile frequently to catch errors early
5. **Save Often**: Use Git or regular backups

## Tips for Success

- **Compile frequently** to catch errors immediately
- **Use meaningful labels** for figures, tables, and sections
- **Keep refs.bib organized** with clear citation keys
- **Comment your LaTeX** for future reference
- **Check APA guidelines** when unsure about formatting
- **Use VS Code's search** (Ctrl+F) to find and replace text quickly

---

**You're ready to start writing your APA-perfect psychology paper!** 🎓

For more detailed information, see:
- `README.md` - Full feature documentation
- `APA_CITATION_GUIDE.md` - Comprehensive citation guide
- Example sections in `src/sections/` - Learn by example
