# Latexmk configuration for psychology template with APA citations
# This ensures Biber is used for biblatex-apa

# Use pdflatex for compilation
$pdf_mode = 1;

# Use biber instead of bibtex for bibliography processing
$biber = 'biber %O %S';
$bibtex_use = 2;  # Use biber

# Compilation rules
$pdflatex = 'pdflatex %O -synctex=1 -interaction=nonstopmode -file-line-error %S';

# Output directory (relative to src/)
$out_dir = '../out';

# Clean up auxiliary files
$clean_ext = 'aux bbl bcf blg fls log run.xml synctex.gz';
