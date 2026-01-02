# Physics Packages Reference

This document lists all packages included in `physics_style.sty` and explains their purpose with examples.

## Mathematical Packages

### amsmath, amssymb, amsthm, amsfonts
**Purpose:** Core mathematical typesetting packages from the American Mathematical Society.

**Key features:**
- `equation`, `align`, `gather` environments for equations
- `\text{}` for text in math mode
- Theorem environments
- Mathematical symbols and fonts

**Example:**
```latex
\begin{align}
    E &= mc^2 \\
    F &= ma
\end{align}
```

### mathtools
**Purpose:** Extensions and fixes for amsmath.

**Key features:**
- Better equation numbering control
- `\DeclarePairedDelimiter` for custom brackets
- Extended matrix commands

### physics
**Purpose:** Comprehensive physics notation package.

**Key features:**
- Derivatives: `\dv{x}{t}`, `\pdv{f}{x}`
- Vectors: `\vb{v}`, `\grad`, `\div`, `\curl`
- Brackets: `\abs{x}`, `\norm{v}`
- Quantum mechanics: `\comm{A}{B}`, `\acomm{A}{B}`
- Matrix functions: `\tr`, `\Tr`

**Example:**
```latex
\dv{x}{t} = v, \quad \pdv{L}{x} - \dv{t}\pdv{L}{\dot{x}} = 0
```

### braket
**Purpose:** Dirac bra-ket notation for quantum mechanics.

**Features:**
- `\bra{ψ}`, `\ket{φ}`
- `\braket{ψ|φ}`
- `\ketbra{i|j}`

**Example:**
```latex
\bra{\psi}\hat{H}\ket{\phi} = E\braket{\psi}{\phi}
```

## Units and Quantities

### siunitx
**Purpose:** Proper typesetting of SI units and quantities.

**Key commands:**
- `\SI{value}{unit}` - Quantity with unit
- `\si{unit}` - Unit only
- `\num{number}` - Number formatting
- `\SIrange{min}{max}{unit}` - Range of values
- `\SIlist{val1;val2;val3}{unit}` - List of values

**Example:**
```latex
\SI{3e8}{\meter\per\second}  % 3×10⁸ m/s
\SI{0.511}{\mega\electronvolt}  % 0.511 MeV
\SI{1.5 +- 0.1}{\meter}  % 1.5 ± 0.1 m
```

**Common units:**
- Length: `\meter`, `\kilo\meter`, `\nano\meter`
- Mass: `\kilogram`, `\gram`
- Time: `\second`, `\milli\second`
- Energy: `\joule`, `\electronvolt`, `\giga\electronvolt`
- Electric: `\volt`, `\ampere`, `\coulomb`
- Magnetic: `\tesla`, `\weber`

## Graphics and Figures

### graphicx
**Purpose:** Include external images.

**Commands:**
```latex
\includegraphics[width=0.5\textwidth]{image.pdf}
\includegraphics[height=5cm, angle=90]{figure.png}
```

### float
**Purpose:** Better control of float placement.

**Key feature:**
- `[H]` option forces exact placement

**Example:**
```latex
\begin{figure}[H]  % Place exactly here
    \centering
    \includegraphics{plot.pdf}
\end{figure}
```

### caption & subcaption
**Purpose:** Customize captions and create subfigures.

**Example:**
```latex
\begin{figure}
    \begin{subfigure}{0.45\textwidth}
        \includegraphics{fig1.pdf}
        \caption{First subfigure}
    \end{subfigure}
    \begin{subfigure}{0.45\textwidth}
        \includegraphics{fig2.pdf}
        \caption{Second subfigure}
    \end{subfigure}
    \caption{Overall caption}
\end{figure}
```

### tikz & pgfplots
**Purpose:** Create vector graphics and professional plots.

**TikZ example (diagrams):**
```latex
\begin{tikzpicture}
    \draw[->] (0,0) -- (4,0) node[right] {$x$};
    \draw[->] (0,0) -- (0,3) node[above] {$y$};
    \draw[thick, blue] (0,0) -- (3,2);
\end{tikzpicture}
```

**PGFPlots example (data plots):**
```latex
\begin{tikzpicture}
    \begin{axis}[xlabel=$x$, ylabel=$y$]
        \addplot[blue] {x^2};
        \addplot[red] {exp(x)};
    \end{axis}
\end{tikzpicture}
```

### circuitikz
**Purpose:** Draw electronic circuit diagrams.

**Example:**
```latex
\begin{circuitikz}
    \draw (0,0) to[battery, l=$V$] (0,2)
          to[R=$R$] (2,2)
          to[C=$C$] (2,0) -- (0,0);
\end{circuitikz}
```

### feynmp
**Purpose:** Draw Feynman diagrams for particle physics.

**Note:** Requires metapost for compilation.

### booktabs
**Purpose:** Professional table formatting.

**Commands:**
- `\toprule`, `\midrule`, `\bottomrule` - Table lines
- `\cmidrule` - Partial horizontal lines

**Example:**
```latex
\begin{table}
    \begin{tabular}{lcc}
        \toprule
        Particle & Mass & Charge \\
        \midrule
        Electron & 0.511 MeV & -e \\
        Proton & 938.3 MeV & +e \\
        \bottomrule
    \end{tabular}
\end{table}
```

### multirow & array
**Purpose:** Complex table structures.

**Example:**
```latex
\multirow{2}{*}{Text} & Column 2 \\
                      & Column 3 \\
```

## Code Listings

### listings
**Purpose:** Include source code with syntax highlighting.

**Example:**
```latex
\begin{lstlisting}[language=Python, caption=Example]
def calculate(x):
    return x**2
\end{lstlisting}

% Include external file
\lstinputlisting[language=C++]{code/example.cpp}

% Inline code
\lstinline|E = m*c**2|
```

**Supported languages:** Python, C, C++, Java, MATLAB, R, Fortran, and many more.

### xcolor
**Purpose:** Extended color support.

**Usage:**
```latex
\textcolor{red}{Red text}
\colorbox{yellow}{Highlighted text}
\definecolor{myblue}{rgb}{0.2, 0.4, 0.8}
```

## Bibliography and References

### natbib
**Purpose:** Bibliography management with flexible citation styles.

**Citation commands:**
```latex
\citep{key}        % (Author, Year)
\citet{key}        % Author (Year)
\citep[p.~5]{key}  % (Author, Year, p. 5)
\citep{key1,key2}  % Multiple citations
```

**Styles:**
- `plainnat` - Plain style
- `abbrvnat` - Abbreviated
- `unsrtnat` - Unsorted (by citation order)

### hyperref
**Purpose:** Create hyperlinks in PDF.

**Features:**
- Clickable table of contents
- Clickable references
- External URLs: `\url{...}`, `\href{url}{text}`

### cleveref
**Purpose:** Intelligent cross-referencing.

**Commands:**
```latex
\cref{eq:einstein}   % eq. (1)
\Cref{fig:plot}      % Figure 1
\cref{sec:intro,sec:methods}  % sections 2 and 3
```

**Automatically adds correct prefix:** equation, figure, table, section, etc.

## Text and Language

### babel
**Purpose:** Multi-language support.

**Usage:**
```latex
\usepackage[ngerman,english]{babel}
\selectlanguage{english}  % Switch language
```

### parskip
**Purpose:** Paragraph formatting without indentation.

### comment
**Purpose:** Multi-line comments.

```latex
\begin{comment}
This entire block is commented out
and won't appear in the output.
\end{comment}
```

### xspace
**Purpose:** Intelligent spacing after custom commands.

## Page Layout

### fancyhdr
**Purpose:** Custom headers and footers.

**Example:**
```latex
\pagestyle{fancy}
\fancyhead[L]{Chapter Title}
\fancyhead[R]{\thepage}
```

### tocloft
**Purpose:** Customize table of contents appearance.

### titlesec
**Purpose:** Customize section title formatting.

### enumitem
**Purpose:** Customize lists (itemize, enumerate, description).

**Example:**
```latex
\begin{itemize}[label=→]
    \item Custom bullet point
\end{itemize}
```

## Additional Useful Packages (Not Included)

These packages are commonly used in physics documents but not included by default. Add them to `physics_style.sty` if needed:

### tensor
**Purpose:** Index notation for tensors.
```latex
\tensor{R}{^\mu_\nu^\rho_\sigma}
```

### algorithm2e
**Purpose:** Algorithm pseudocode.

### chemfig
**Purpose:** Chemical structures and reactions.

### units (alternative to siunitx)
**Purpose:** Simpler unit formatting.

### biblatex
**Purpose:** Modern bibliography system (alternative to natbib).

## Getting Package Documentation

To view detailed documentation for any package:
```bash
texdoc package-name
```

Examples:
- `texdoc siunitx`
- `texdoc tikz`
- `texdoc physics`
- `texdoc pgfplots`

## Online Resources

- **CTAN (Package Archive):** https://ctan.org
- **TikZ Examples:** http://www.texample.net/tikz/
- **TeX StackExchange:** https://tex.stackexchange.com
- **Detexify (Symbol Search):** http://detexify.kirelabs.org/classify.html
