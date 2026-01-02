# LaTeX Template for Physics Students 📐

A comprehensive and well-organized LaTeX template designed specifically for master's physics students writing academic documents, reports, and theses in VS Code. This template includes all the essential packages and examples you need for professional physics documentation.

## ✨ Features

### 📦 Comprehensive Physics Packages
- **Mathematical typesetting**: `amsmath`, `amssymb`, `mathtools`, `physics`
- **Quantum mechanics**: `braket` for Dirac notation, custom QM commands
- **Units and quantities**: `siunitx` for proper SI unit formatting
- **Figures and plots**: `tikz`, `pgfplots`, `circuitikz` for professional graphics
- **Code listings**: Syntax-highlighted code blocks for Python, C++, MATLAB, etc.
- **Bibliography**: `natbib` for reference management
- **Cross-references**: `cleveref` for intelligent referencing

### 📚 Example Document Included
The template includes a comprehensive example document demonstrating:
- Mathematical equations and operators
- Quantum mechanics notation (bra-ket, commutators, etc.)
- SI units and physical constants
- Creating figures with TikZ and PGFPlots
- Circuit diagrams
- Code listings in multiple languages
- Professional tables
- Bibliography and citations

### 🗂️ Organized File Structure
```
├── src/                          # Source files
│   ├── main.tex                 # Main document
│   ├── physics_style.sty        # Unified physics style package
│   ├── refs.bib                 # Bibliography file
│   ├── sections/                # Document sections (modular)
│   │   ├── 01_introduction.tex
│   │   ├── 02_mathematics.tex
│   │   ├── 03_units.tex
│   │   ├── 04_figures.tex
│   │   ├── 05_code.tex
│   │   ├── 06_tables.tex
│   │   ├── 07_bibliography.tex
│   │   └── 08_advanced.tex
│   ├── figures/                 # Images and diagrams
│   └── code/                    # Code examples
│       └── example_numerov.py   # Example Python script
├── out/                         # Compiled output (PDF, aux files)
├── .vscode/                     # VS Code LaTeX Workshop settings
│   └── settings.json
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- LaTeX distribution (TeX Live, MiKTeX, or MacTeX)
- VS Code with LaTeX Workshop extension (recommended)
- Git (for cloning)

### Option 1: Use this Template (Recommended)
1. Click the **"Use this template"** button at the top of this repository
2. Choose **"Create a new repository"**
3. Name your new repository and set visibility
4. Clone your new repository locally
5. Open in VS Code and start editing `src/main.tex`

### Option 2: Clone Directly
```bash
git clone https://github.com/Lokkel/latex_templatev2.git your-project-name
cd your-project-name
rm -rf .git
git init
git add .
git commit -m "Initial commit from template"
```

## 📝 Compilation

### Using VS Code (Recommended)
1. Open `src/main.tex` in VS Code
2. Press `Ctrl+Alt+B` (Windows/Linux) or `Cmd+Option+B` (Mac)
3. The PDF will be generated in the `out/` directory
4. Press `Ctrl+Alt+V` to view the PDF

### Using Command Line
```bash
cd src

# Option 1: Using latexmk (recommended, handles everything automatically)
latexmk -pdf -output-directory=../out main.tex

# Option 2: Using pdflatex manually
pdflatex -output-directory=../out main.tex
cd ../out
bibtex main
cd ../src
pdflatex -output-directory=../out main.tex
pdflatex -output-directory=../out main.tex
```

## 📖 What's New and How to Use It

### New Unified Style Package: `physics_style.sty`
Replaces the old redundant style files with a single, well-organized package containing:

#### Mathematical Commands
```latex
% Number sets
\N, \Z, \Q, \R, \C  % Natural, integers, rationals, reals, complex

% Constants
\E^{\I\pi} = -1     % Euler's constant and imaginary unit
\D x                % Differential d (roman)

% Vectors and matrices
\bs{v}              % Bold vector
\diag(-1,+1,+1,+1)  % Diagonal matrix
```

#### Quantum Mechanics
```latex
% Dirac notation
\ket{\psi}                    % Ket vector
\bra{\phi}                    % Bra vector
\braket{\psi}{\phi}           % Inner product
\ketbra{i}{j}                 % Outer product

% Operators
\comm{\hat{A}}{\hat{B}}       % Commutator
\Laplace f                    % Laplace operator
\Quabla                       % D'Alembert operator
```

#### Physics Package Features
```latex
% Derivatives (from physics package)
\dv{x}{t}                     % dx/dt
\pdv{f}{x}                    % ∂f/∂x
\dv[2]{x}{t}                  % d²x/dt²

% Vectors
\vb{E}, \grad \phi, \div{\vb{E}}, \curl{\vb{B}}

% Brackets
\abs{x}, \norm{\psi}, \avg{x}
```

#### SI Units with siunitx
```latex
\SI{1.5}{\meter}                        % 1.5 m
\SI{100}{\giga\electronvolt}            % 100 GeV
\SI{3e8}{\meter\per\second}             % 3×10⁸ m/s
\SI{0.511 +- 0.001}{\mega\electronvolt} % 0.511 ± 0.001 MeV
\SIrange{10}{100}{\kelvin}              % 10 K to 100 K
```

#### Creating Figures with TikZ
```latex
\begin{figure}[h]
    \centering
    \begin{tikzpicture}
        \draw[->] (0,0) -- (4,0) node[right] {$x$};
        \draw[->] (0,0) -- (0,3) node[above] {$y$};
        \draw[thick, blue] (0,0) -- (3,2);
    \end{tikzpicture}
    \caption{Simple TikZ diagram}
\end{figure}
```

#### Professional Plots with PGFPlots
```latex
\begin{tikzpicture}
    \begin{axis}[
        xlabel={Energy $E$ [\si{\electronvolt}]},
        ylabel={Cross section [\si{\barn}]}
    ]
    \addplot[blue, thick] {1/x^2};
    \end{axis}
\end{tikzpicture}
```

#### Code Listings
```latex
\begin{lstlisting}[language=Python, caption={Example Python code}]
import numpy as np
def calculate_energy(mass, speed_of_light=3e8):
    return mass * speed_of_light**2
\end{lstlisting}
```

#### Circuit Diagrams
```latex
\begin{circuitikz}
    \draw (0,0) to[battery1, l=$V_0$] (0,2)
          to[R, l=$R$] (2,2)
          to[C, l=$C$] (2,0) -- (0,0);
\end{circuitikz}
```

## 🎯 Getting Started with Your Project

1. **Review the example document**: Compile `main.tex` to see all features in action
2. **Customize for your needs**: 
   - Edit `main.tex` to replace example content
   - Modify document metadata (title, author, date)
   - Add your sections in `sections/` directory
3. **Add your references**: Update `refs.bib` with your bibliography
4. **Add figures**: Place images in `figures/` directory
5. **Include code**: Add code files to `code/` directory
6. **Language**: Switch between English/German by changing `\selectlanguage{english}` in `main.tex`

## 🔧 Customization

### Modifying the Style
Edit `src/physics_style.sty` to:
- Add more custom commands
- Include additional packages
- Modify theorem environments
- Customize code listing colors
- Adjust page headers/footers

### Document Class Options
In `main.tex`, change the document class for different formats:
```latex
\documentclass[a4paper,11pt]{article}     % For short papers
\documentclass[a4paper,11pt]{report}      % For reports (current)
\documentclass[a4paper,11pt]{book}        % For books/theses
```

## 📚 Package Documentation

For detailed documentation on included packages:
- **siunitx**: `texdoc siunitx`
- **tikz/pgfplots**: `texdoc tikz`, `texdoc pgfplots`
- **physics**: `texdoc physics`
- **listings**: `texdoc listings`
- **natbib**: `texdoc natbib`

## 💡 Tips for Large Documents

- Keep each chapter in a separate file in `sections/`
- Use `\input{}` to include section files
- Organize figures by chapter in subdirectories
- Use meaningful labels for cross-references
- Comment your LaTeX code for future reference
- Use version control (Git) to track changes

## 🤝 Contributing

Feel free to submit issues and enhancement requests! Contributions to improve the template are welcome.

## 📄 License

This template is available under the MIT License. Use it freely for your projects!

---

**Happy LaTeX writing!** 📝✨
