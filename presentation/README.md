# libKriging 2 presentation

- `libKriging-ioslides.pdf`: the slides, linked from the [organization page](https://github.com/libKriging).
- `libKriging-ioslides.Rmd`: their source (R Markdown / ioslides, Python code run through reticulate).
- `data/`, `img/`: benchmark results and figures. `data/*.csv` are written by `bench.py`; `data/duqling*` and
  `img/scalability_*.png` are copies from `bench/duqling` and `docs/math/images` of
  [libKriging](https://github.com/libKriging/libKriging).

The PDF is not rebuilt automatically. After a change of the source:

```shell
# R: rmarkdown, reticulate; Python: pylibkriging >= 2.0, numpy, matplotlib, scikit-learn
RETICULATE_PYTHON=$(which python3) Rscript -e 'rmarkdown::render("libKriging-ioslides.Rmd")'
# Node.js: playwright; poppler-utils, ImageMagick. Also updates ../profile/libKriging-slides.png
node make-pdf.js
```
