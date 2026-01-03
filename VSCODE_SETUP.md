# VS Code Setup Guide for Psychology LaTeX Template

This guide explains how to set up and use VS Code for writing psychology papers with this template.

## Prerequisites

1. **LaTeX Distribution**: TeX Live, MiKTeX, or MacTeX installed
2. **VS Code**: Latest version installed
3. **This Template**: Cloned or downloaded to your computer

## Step 1: Install LaTeX Workshop Extension

1. Open VS Code
2. Click the Extensions icon (Ctrl+Shift+X / Cmd+Shift+X)
3. Search for "LaTeX Workshop"
4. Click "Install" on "LaTeX Workshop" by James Yu
5. Wait for installation to complete

## Step 2: Open the Template

1. File → Open Folder
2. Navigate to and select the template folder
3. VS Code will open with the project structure visible

## Pre-Configured Settings

The template includes `.vscode/settings.json` with optimized settings for psychology papers:

### Automatic Compilation
- **Auto-compile on save**: Enabled
- **Biber backend**: Configured for APA citations
- **Output directory**: `../out` (keeps source folder clean)

### Build Recipes
Two compilation options available:

1. **latexmk** (Default, Recommended)
   - Automatically handles all compilation passes
   - Runs Biber when needed
   - Most reliable for beginners

2. **pdflatex → biber → pdflatex × 2**
   - Manual control over compilation steps
   - Useful for debugging

## Basic Usage

### Compile Your Document
1. Open `src/main.tex`
2. Press `Ctrl+Alt+B` (Windows/Linux) or `Cmd+Option+B` (macOS)
3. Watch the build progress in the Output panel (View → Output → LaTeX Workshop)

### View the PDF
- **Automatic**: PDF opens automatically after successful compilation
- **Manual**: Press `Ctrl+Alt+V` (Windows/Linux) or `Cmd+Option+V` (macOS)
- **Side-by-side**: The PDF updates automatically as you edit

### Forward/Inverse Search (SyncTeX)
- **Forward**: Ctrl+Click (or Cmd+Click) in `.tex` file → jumps to that location in PDF
- **Inverse**: Ctrl+Click (or Cmd+Click) in PDF → jumps to that line in `.tex` file

This is incredibly useful for navigating large documents!

## Keyboard Shortcuts

### Essential
- `Ctrl+Alt+B` / `Cmd+Option+B` - **Build** (compile) document
- `Ctrl+Alt+V` / `Cmd+Option+V` - **View** PDF
- `Ctrl+Alt+J` / `Cmd+Option+J` - **Jump** to PDF location (SyncTeX)
- `Ctrl+Alt+C` / `Cmd+Option+C` - **Clean** auxiliary files

### Navigation
- `Ctrl+P` / `Cmd+P` - Quick file open
- `Ctrl+Shift+F` / `Cmd+Shift+F` - Search across all files
- `Ctrl+G` / `Cmd+G` - Go to line number
- `F12` - Go to definition (for labels)

### Editing
- `Ctrl+/` / `Cmd+/` - Toggle line comment
- `Ctrl+D` / `Cmd+D` - Select next occurrence
- `Ctrl+Shift+L` / `Cmd+Shift+L` - Select all occurrences
- `Alt+Up/Down` / `Option+Up/Down` - Move line up/down

## LaTeX Workshop Features

### IntelliSense (Auto-completion)
Type `\` to see command suggestions:
- `\parencite{` → shows available citations
- `\ref{` → shows available labels
- `\begin{` → shows available environments

### Snippets
Pre-defined shortcuts that expand:
- `BFI` → Creates a figure environment
- `BTA` → Creates a table environment
- `BEQ` → Creates an equation environment

Type the shortcut and press Tab to expand.

### Citation Picker
1. Type `\parencite{`
2. Start typing author name or citation key
3. Select from the dropdown list
4. Press Enter

This searches your `refs.bib` file automatically!

### Linting (Error Checking)
Red underlines indicate errors:
- Hover to see the error message
- Click "Problems" tab to see all errors
- Fix errors before compiling

### Build Status
Bottom bar shows:
- ✓ Build succeeded
- ✗ Build failed (click to see errors)
- ⟳ Build in progress

## Troubleshooting

### Build Not Starting
**Problem**: Nothing happens when you press Ctrl+Alt+B

**Solutions**:
1. Check you're editing a `.tex` file
2. Open Command Palette (Ctrl+Shift+P / Cmd+Shift+P)
3. Type "LaTeX Workshop: Build LaTeX project"
4. Select and run

### Citations Not Working
**Problem**: Citations appear as `[?]` or errors about undefined references

**Solutions**:
1. Make sure Biber is installed: Open terminal and type `biber --version`
2. Clean auxiliary files: Ctrl+Alt+C / Cmd+Option+C
3. Rebuild: Ctrl+Alt+B / Cmd+Option+B
4. Check `refs.bib` for syntax errors

### PDF Not Updating
**Problem**: PDF doesn't reflect recent changes

**Solutions**:
1. Clean and rebuild:
   - Ctrl+Alt+C / Cmd+Option+C (clean)
   - Ctrl+Alt+B / Cmd+Option+B (rebuild)
2. Close and reopen PDF viewer
3. Check build completed successfully (green checkmark)

### Cannot Find File
**Problem**: Error about missing files or images

**Solutions**:
1. Check file paths are relative to `main.tex`
2. Images should be in `src/figures/`
3. Use forward slashes: `figures/myimage.png` (not backslashes)

### Slow Compilation
**Problem**: Building takes a long time

**Solutions**:
1. Use `latexmk` recipe (configured by default)
2. Avoid compiling on every save:
   - Open settings: Ctrl+, / Cmd+,
   - Search "latex-workshop.latex.autoBuild"
   - Set to "onSave" or "never"
3. Comment out unused packages in `psychology_style.sty`

## Advanced Features

### Multi-file Projects
The template uses `\input{}` to include sections. VS Code handles this automatically:
- Ctrl+Click on `\input{sections/01_introduction}` opens that file
- Build works from any file in the project

### Custom Build Recipe
To modify compilation:
1. Open `.vscode/settings.json`
2. Edit the `latex-workshop.latex.recipes` section
3. Save and restart VS Code

### Spell Checking
VS Code has built-in spell checking:
1. Install "Code Spell Checker" extension
2. It will underline misspelled words
3. Right-click → Suggestions to fix

### Git Integration
VS Code has Git built-in:
- Source Control icon shows changes
- Commit, push, pull directly from VS Code
- View diff for any changed file

## Tips for Productivity

### 1. Use Multiple Panes
- Split editor: Ctrl+\ / Cmd+\
- View `.tex` file and PDF side-by-side
- Or edit multiple sections simultaneously

### 2. Zen Mode
- View → Appearance → Zen Mode (Ctrl+K Z / Cmd+K Z)
- Distraction-free writing
- Press Esc twice to exit

### 3. Outline View
- Click "OUTLINE" in Explorer sidebar
- Shows document structure (sections, subsections)
- Click to jump to any section

### 4. Snippets for Psychology
Create custom snippets for common patterns:
1. File → Preferences → User Snippets → latex.json
2. Add snippets for statistical reporting, citations, etc.

Example snippet:
```json
"APA t-test": {
  "prefix": "ttest",
  "body": "\\stat{t}{${1:df}}{${2:value}}{${3:p-value}}",
  "description": "APA format t-test"
}
```

### 5. Search in Bibliography
- Open `refs.bib`
- Ctrl+F / Cmd+F to search
- Find citation keys quickly

## Recommended Extensions

Beyond LaTeX Workshop, consider:

1. **Code Spell Checker** - Spell checking
2. **Better Comments** - Colored comments
3. **Bracket Pair Colorizer** - Matches brackets with colors
4. **GitLens** - Enhanced Git integration
5. **Markdown All in One** - For README editing

## Customizing VS Code

### Theme
- File → Preferences → Color Theme
- Choose a theme comfortable for long writing sessions
- "Quiet Light" or "GitHub Light" are good for light backgrounds

### Font Size
- File → Preferences → Settings
- Search "Font Size"
- Increase for comfort (14-16 recommended)

### Word Wrap
- View → Word Wrap (Alt+Z)
- Makes long lines readable without scrolling

## Getting Help

### LaTeX Workshop Documentation
- Open Command Palette (Ctrl+Shift+P / Cmd+Shift+P)
- Type "LaTeX Workshop: Open Documentation"

### View Build Log
- Click "Output" tab (View → Output)
- Select "LaTeX Workshop" from dropdown
- See detailed compilation messages

### Check Extension Status
- Click Extensions icon
- Search "LaTeX Workshop"
- Ensure it's enabled (not disabled)

---

**You're now ready to write efficiently in VS Code!** 

Happy writing! 📝✨
