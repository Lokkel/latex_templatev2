# Migration from Old Style Files

## Summary

This template originally had two style files (`style.sty` and `detektor_style.sty`) that have been replaced with a single, unified `physics_style.sty` file. The old files are preserved for backward compatibility but should not be used in new projects.

## What Changed

### Old Structure
```
src/
├── style.sty              # Main style with many packages
├── detektor_style.sty     # Additional/duplicate packages
└── main.tex               # Used both style files
```

### New Structure
```
src/
├── physics_style.sty      # Unified, well-organized style
├── main.tex               # Uses only physics_style.sty
├── style.sty              # [DEPRECATED] Old style file
└── detektor_style.sty     # [DEPRECATED] Old style file
```

## Why the Change?

1. **Eliminated Redundancy:** Both old files imported the same packages (siunitx, tikz, pgfplots, etc.)
2. **Better Organization:** New file has clear sections with comments
3. **More Packages:** Added useful packages like braket, circuitikz, booktabs, cleveref
4. **Cleaner Code:** Removed commented-out code and duplicate definitions
5. **English by Default:** Language support is now explicit in main.tex

## Migration Guide

If you have an existing document using the old style files:

### Option 1: Switch to New Style (Recommended)

1. In your `main.tex`, replace:
   ```latex
   \usepackage{style}
   ```
   with:
   ```latex
   \usepackage{physics_style}
   ```

2. Remove any other style imports like:
   ```latex
   \usepackage{detektor_style}  % Remove this line
   ```

3. Test compilation and fix any issues (most code should work unchanged)

### Option 2: Keep Using Old Styles

If you need to keep using the old style files (e.g., for an existing document):
- They are still present in the repository
- Simply don't update your `\usepackage{}` statements
- Note: Old files won't receive updates or new features

## What Was Added in physics_style.sty

### New Packages
- **braket:** Dirac bra-ket notation (better than manual implementation)
- **circuitikz:** Electronic circuit diagrams
- **feynmp:** Feynman diagrams for particle physics
- **booktabs:** Professional table formatting
- **multirow:** Advanced table structures
- **caption/subcaption:** Better caption control
- **cleveref:** Intelligent cross-referencing
- **tocloft:** Customize table of contents
- **enumitem:** Better list customization

### Better Organization
- Clear section headers for different package categories
- Comprehensive comments explaining each package
- Custom commands grouped by purpose
- Theorem environments pre-defined

### Improved Custom Commands
- Extended mathematical operators
- More quantum mechanics commands
- Better operator definitions
- Cleaner implementation

## Package Comparison

| Feature | Old (style.sty) | New (physics_style.sty) |
|---------|----------------|------------------------|
| Math packages | ✓ | ✓ (organized) |
| siunitx | ✓ | ✓ (with config) |
| tikz/pgfplots | ✓ | ✓ (updated) |
| QM notation | Partial | ✓ (with braket) |
| Code listings | ✓ | ✓ (improved style) |
| Tables | Basic | ✓ (with booktabs) |
| Circuit diagrams | ✗ | ✓ |
| Feynman diagrams | ✗ | ✓ |
| Smart references | ✗ | ✓ (cleveref) |
| Subfigures | ✓ | ✓ (improved) |
| Bibliography | ✓ | ✓ (same) |
| Custom commands | ✓ | ✓ (more complete) |
| Documentation | Minimal | ✓ (extensive) |

## Troubleshooting Migration Issues

### Issue: "Command already defined"
**Cause:** You may have custom commands in your document that conflict with new commands.

**Solution:** Rename your custom commands or comment out conflicting definitions in physics_style.sty

### Issue: "Package conflict"
**Cause:** Your document loads a package that conflicts with physics_style.sty

**Solution:** 
1. Load your custom packages after physics_style.sty
2. Or modify physics_style.sty to remove the conflicting package

### Issue: Different output appearance
**Cause:** New style has different default settings (e.g., paragraph spacing, headers)

**Solution:**
1. Customize settings in physics_style.sty
2. Or override specific settings in your main.tex after loading the package

### Issue: Missing \graphicspath
**Cause:** Old style set graphics path to `figures/`, new style does too

**Solution:** Make sure your images are in the `figures/` subdirectory

## Recommendations

### For New Projects
- **Always use physics_style.sty**
- Follow the new file structure (sections/, code/, figures/)
- Use the provided examples as a starting point

### For Existing Projects
- **Consider migrating to physics_style.sty** for new features
- Test thoroughly after migration
- Keep old style files as backup during transition

### For Collaboration
- Agree on which style to use before starting
- Document any custom modifications
- Use version control (Git) to track changes

## Future Plans

- Old style files (`style.sty`, `detektor_style.sty`) will eventually be removed
- They are kept temporarily for backward compatibility
- New features will only be added to `physics_style.sty`

## Questions?

If you have questions about migration:
1. Check the [PACKAGES.md](PACKAGES.md) for package documentation
2. Review the example document in main.tex
3. Consult the [COMPILATION_GUIDE.md](COMPILATION_GUIDE.md) for build issues
4. Open an issue on GitHub for help
