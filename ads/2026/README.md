# ICCQ 2026 Ads

Here we keep our ads.

To compile, just run `make`.

You need to have (they all are Homebrew installable)
[GNU `make`](https://www.gnu.org/software/make/) 4+,
[GNU `sed`](https://www.gnu.org/software/sed/),
[`poppler`](https://poppler.freedesktop.org/),
[`gs`](https://www.ghostscript.com/),
and
LaTeX (with `latexmk` and `xelatex`)
installed.

On macOS, Homebrew installs the GNU versions as `gmake` and `gsed`.
Add their `gnubin` directories to your `PATH`,
  because the build calls `make` and `sed`:

```bash
PATH="$(brew --prefix make)/libexec/gnubin:$PATH"
PATH="$(brew --prefix gnu-sed)/libexec/gnubin:$PATH"
```
