# LaTeX Template Repository

A clean and organized LaTeX template for academic papers, reports, and thesis projects.

## 🚀 Quick Start

### Option 1: Use this Template (Recommended)
1. Click the **"Use this template"** button at the top of this repository
2. Choose **"Create a new repository"**
3. Name your new repository and set visibility
4. Clone your new repository locally

### Option 2: Clone Directly
```bash
git clone https://github.com/Lokkel/latex_templatev2.git your-project-name
cd your-project-name
rm -rf .git
git init
git add .
git commit -m "Initial commit from template"
```

## 📁 Project Structure

```
├── src/                    # Source files
│   ├── main.tex           # Main LaTeX document
│   ├── style.sty          # Custom style definitions
│   ├── detektor_style.sty # Additional style file
│   ├── refs.bib           # Bibliography file
│   ├── figures/           # Images and figures
│   └── code/              # Code snippets and scripts
├── plots/                 # Generated plots and charts
├── out/                   # Compiled output files
└── README.md             # This file
```

## 🛠️ Getting Started with Your Project

1. **Edit `src/main.tex`**: Replace the placeholder content with your actual document
2. **Update bibliography**: Add your references to `src/refs.bib`
3. **Customize styles**: Modify `src/style.sty` for your specific formatting needs
4. **Add figures**: Place images in `src/figures/`
5. **Include code**: Add code files to `src/code/`

## 📝 Compilation

To compile your LaTeX document:

```bash
# Navigate to the src directory
cd src

# Compile with pdflatex (run multiple times for references)
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

Or use your preferred LaTeX editor (VS Code with LaTeX Workshop, Overleaf, TeXmaker, etc.)

## 🔧 Customization

### Style Files
- `style.sty`: Main style definitions and packages
- `detektor_style.sty`: Additional specialized styling

### Document Class
Current setup uses `report` class. You can change this in `main.tex`:
- `article` for papers
- `book` for longer documents
- `thesis` for thesis documents (if available)

## 📚 Dependencies

Common LaTeX packages included:
- `geometry` for page layout
- `babel` for language support (currently German)
- Custom style files for formatting

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

This template is available under the MIT License. Use it freely for your projects!

---

**Happy LaTeX writing!** 📝✨
Hehe
