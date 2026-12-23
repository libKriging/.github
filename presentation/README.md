# libKriging 2 presentation

Slides: [libKriging-ioslides.pdf](https://github.com/libKriging/.github/blob/presentation-pdf/libKriging-ioslides.pdf)

- `libKriging-ioslides.Rmd`: source (R Markdown / ioslides, Python code run through reticulate).
- `data/`, `img/`: benchmark results and figures. `data/*.csv` are written by `bench.py`; `data/duqling*` and
  `img/scalability_*.png` are copies from `bench/duqling` and `docs/math/images` of
  [libKriging](https://github.com/libKriging/libKriging).
- `make-pdf.js`: HTML slides to PDF, and preview image of the organization page.

The workflow [presentation.yml](../.github/workflows/presentation.yml) builds the PDF: as an artifact of the run on a pull
request, on the branch `presentation-pdf` once merged. The benchmarks are not run again. To build it locally:

```shell
# R: rmarkdown, reticulate; Python: requirements.txt (Python 3.12, Linux x86-64)
RETICULATE_PYTHON=$(which python3) Rscript -e 'rmarkdown::render("libKriging-ioslides.Rmd")'
# Node.js: playwright; poppler-utils, ImageMagick; font of the figures: Inter (fonts-inter)
node make-pdf.js
```
