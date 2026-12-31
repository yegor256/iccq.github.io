# ICCQ 2026 Ads

Here we keep our ads.

To compile, just run `make`.

You need to have (they all are Homebrew installable)
[GNU `make`](https://www.gnu.org/software/make/) 4+,
[`poppler`](https://poppler.freedesktop.org/),
[`gs`](https://www.ghostscript.com/),
and
LaTeX (with `latexmk` and `xelatex`)
installed.

On macOS, Homebrew installs GNU `make` as `gmake`.
Add its `gnubin` directory to your `PATH`,
  so that `make` runs the GNU version:

```bash
PATH="$(brew --prefix make)/libexec/gnubin:$PATH"
```
