# Quick Reference Card 🚀

A quick cheat sheet for the most commonly used commands in this physics LaTeX template.

## 📐 Mathematics

### Basic Math
```latex
$E = mc^2$                           % Inline math
\[E = mc^2\]                         % Display math (unnumbered)
\begin{equation}                      % Numbered equation
    E = mc^2
    \label{eq:einstein}
\end{equation}
```

### Common Symbols
```latex
\N, \Z, \Q, \R, \C                   % Number sets: ℕ, ℤ, ℚ, ℝ, ℂ
\alpha, \beta, \gamma, \Delta        % Greek letters
\hbar, \nabla, \partial              % Physics symbols
\infty, \pm, \times, \cdot           % Math operators
```

### Quantum Mechanics
```latex
\ket{\psi}                           % |ψ⟩
\bra{\phi}                           % ⟨φ|
\braket{\psi}{\phi}                  % ⟨ψ|φ⟩
\ketbra{i}{j}                        % |i⟩⟨j|
\comm{\hat{A}}{\hat{B}}              % [Â,B̂]
```

### Derivatives
```latex
\dv{x}{t}                            % dx/dt
\pdv{f}{x}                           % ∂f/∂x
\dv[2]{x}{t}                         % d²x/dt²
\grad \phi                           % ∇φ
\div{\vb{E}}                         % ∇·E
\curl{\vb{B}}                        % ∇×B
```

### Vectors & Operators
```latex
\vb{v}, \vb*{F}                      % Bold vectors: v, F
\abs{x}                              % |x|
\norm{\psi}                          % ‖ψ‖
\avg{x}                              % ⟨x⟩
\Laplace f                           % △f (Laplacian)
```

## 📏 Units & Quantities

```latex
\SI{1.5}{\meter}                     % 1.5 m
\SI{100}{\giga\electronvolt}         % 100 GeV
\SI{3e8}{\meter\per\second}          % 3×10⁸ m/s
\SI{9.8}{\meter\per\second\squared}  % 9.8 m/s²
\SI{0.511 +- 0.001}{\mega\electronvolt} % 0.511 ± 0.001 MeV
\SIrange{10}{100}{\kelvin}           % 10 K to 100 K
\num{6.022e23}                       % 6.022×10²³
```

### Common Units
```latex
\meter, \kilo\meter, \nano\meter     % m, km, nm
\gram, \kilogram                     % g, kg
\second, \milli\second               % s, ms
\joule, \electronvolt                % J, eV
\volt, \ampere, \tesla               % V, A, T
```

## 🖼️ Figures

### Basic Figure
```latex
\begin{figure}[h]
    \centering
    \includegraphics[width=0.6\textwidth]{image.pdf}
    \caption{Figure caption}
    \label{fig:example}
\end{figure}
```

### TikZ Drawing
```latex
\begin{tikzpicture}
    \draw[->] (0,0) -- (4,0) node[right] {$x$};
    \draw[->] (0,0) -- (0,3) node[above] {$y$};
    \draw[thick, blue] (0,0) -- (3,2);
\end{tikzpicture}
```

### Plot
```latex
\begin{tikzpicture}
    \begin{axis}[xlabel=$x$, ylabel=$y$]
        \addplot[blue, thick] {x^2};
    \end{axis}
\end{tikzpicture}
```

### Subfigures
```latex
\begin{figure}
    \begin{subfigure}{0.45\textwidth}
        \includegraphics{fig1.pdf}
        \caption{First}
    \end{subfigure}
    \hfill
    \begin{subfigure}{0.45\textwidth}
        \includegraphics{fig2.pdf}
        \caption{Second}
    \end{subfigure}
    \caption{Overall caption}
\end{figure}
```

## 📊 Tables

```latex
\begin{table}[h]
\centering
\caption{Table caption}
\label{tab:data}
\begin{tabular}{lcc}
\toprule
Item & Value 1 & Value 2 \\
\midrule
Data 1 & 1.5 & 2.3 \\
Data 2 & 4.7 & 5.1 \\
\bottomrule
\end{tabular}
\end{table}
```

## 💻 Code

### Python
```latex
\begin{lstlisting}[language=Python, caption=Python code]
import numpy as np
def f(x):
    return x**2
\end{lstlisting}
```

### Include External File
```latex
\lstinputlisting[language=Python]{code/script.py}
```

### Inline Code
```latex
\lstinline|E = m*c**2|
```

## 📚 References

### Citations
```latex
\citep{key}                          % (Author, Year)
\citet{key}                          % Author (Year)
\citep[p.~5]{key}                    % (Author, Year, p. 5)
\citep{key1,key2}                    % Multiple citations
```

### Cross-References
```latex
\cref{eq:einstein}                   % eq. (1)
\Cref{fig:plot}                      % Figure 1
\cref{tab:data}                      % table 2
\cref{sec:intro}                     % section 3
```

## 🎨 Formatting

### Text Styles
```latex
\textbf{Bold}
\textit{Italic}
\texttt{Monospace}
\emph{Emphasis}
\textcolor{red}{Colored text}
```

### Lists
```latex
\begin{itemize}
    \item First item
    \item Second item
\end{itemize}

\begin{enumerate}
    \item First
    \item Second
\end{enumerate}
```

### Sections
```latex
\chapter{Chapter Title}              % Book/report only
\section{Section Title}
\subsection{Subsection}
\subsubsection{Subsubsection}
```

## 🔧 Environments

### Equations
```latex
\begin{align}
    a &= b \\
    c &= d
\end{align}

\begin{equation*}                    % Unnumbered
    E = mc^2
\end{equation*}
```

### Theorems
```latex
\begin{theorem}
    Statement of theorem.
\end{theorem}

\begin{definition}
    Definition text.
\end{definition}

\begin{example}
    Example text.
\end{example}
```

### Matrices
```latex
\begin{pmatrix}                      % ( )
    a & b \\
    c & d
\end{pmatrix}

\begin{bmatrix}                      % [ ]
    1 & 0 \\
    0 & 1
\end{bmatrix}
```

## 🔗 Special Commands

### Spacing
```latex
\,          % Thin space
\:          % Medium space  
\;          % Thick space
\quad       % Quad space
\qquad      % Double quad
\\          % New line
\newpage    % New page
```

### Boxes and Breaks
```latex
\fbox{text}                          % Framed box
\hfill                               % Horizontal fill
\vspace{1cm}                         % Vertical space
\clearpage                           % Clear page with floats
```

## 📝 Tips

1. **Always label things:** `\label{type:name}` (e.g., `eq:maxwell`, `fig:spectrum`)
2. **Use cleveref:** `\cref{}` adds automatic prefixes
3. **Compile multiple times:** Bibliography and references need 2-3 passes
4. **Use vector graphics:** PDF/SVG for figures, not PNG/JPG
5. **One sentence per line:** Makes Git diffs cleaner

## 🚀 Compilation

```bash
# VS Code: Ctrl+Alt+B (Cmd+Option+B on Mac)

# Command line (from src/)
latexmk -pdf -output-directory=../out main.tex

# Manual
pdflatex -output-directory=../out main.tex
cd ../out && bibtex main && cd ../src
pdflatex -output-directory=../out main.tex
pdflatex -output-directory=../out main.tex
```

## 📖 More Help

- Full documentation: See `PACKAGES.md`
- Compilation guide: See `COMPILATION_GUIDE.md`
- Examples: Compile `main.tex` to see everything in action
- Online: https://tex.stackexchange.com

---

**Pro Tip:** Keep this file open while writing for quick reference! 📌
