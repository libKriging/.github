<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/libKriging/.github/main/logo/libkriging-dark.svg">
  <img alt="libKriging" src="https://raw.githubusercontent.com/libKriging/.github/main/logo/libkriging.svg" height="120">
</picture>

This organization is dedicated to the libKriging project: a C++ library for Kriging / Gaussian process regression, with bindings for Python, R, Julia, Octave and Matlab. It targets fast and robust surrogate models for design of experiments, Bayesian optimization and machine learning.

[Documentation](https://libkriging.readthedocs.io) · [Gallery of examples](https://libkriging.github.io/gallery/) · [Source code](https://github.com/libKriging/libKriging) · [Releases](https://github.com/libKriging/libKriging/releases) · [Slides (PDF)](https://github.com/libKriging/.github/blob/presentation-pdf/TL_DR.pdf)

## Presentation

[![Slides of the libKriging 2 presentation](https://raw.githubusercontent.com/libKriging/.github/presentation-pdf/libKriging-slides.png)](https://github.com/libKriging/.github/blob/presentation-pdf/TL_DR.pdf)

[**libKriging 2 slides (PDF)**](https://github.com/libKriging/.github/blob/presentation-pdf/TL_DR.pdf): features, mathematical background, Python examples, comparison with other packages ([source](https://github.com/libKriging/.github/tree/main/presentation)).

## Features

Version 2 (release candidate, see [Installation](#installation)):

* __Models__:
  * `Kriging`: ordinary / universal Kriging, without noise, with a __nugget__ (homoskedastic) or a known __noise__ variance per observation (heteroskedastic)
  * `WarpKriging`: one transformation per input, fitted with the model (Box-Cox, Kumaraswamy, knots, monotone neural network, ...), including __categorical__ and __ordinal__ inputs
  * `MLPKriging`: neural network feature map over all inputs (deep kernel)
  * `NestedKriging`: aggregation of sub-models for large designs
* __Kernels__: Gaussian, exponential, Matérn 3/2 and 5/2
* __Fit__ of the hyper-parameters by log-likelihood, leave-one-out or log-marginal-posterior, with analytic gradients and multi-start
* __Large designs__: Vecchia and Nyström approximations, `NestedKriging`, selection of a subset of the data
* __Operations__: predict (with derivatives), simulate, incremental update of a model and of its simulations, save / load across languages
* __Python__: [scikit-learn](https://scikit-learn.org) compatible estimators (`pylibkriging.sklearn`)
* __Comparison__ with other packages: [notebooks](https://github.com/libKriging/libKriging/tree/master/docs/comparisons) and [benchmarks](https://github.com/libKriging/libKriging/tree/master/bench)

## Installation

| Language | Package |
|---|---|
| Python | `pip install pylibkriging` ([PyPI](https://pypi.org/project/pylibkriging/)) |
| R | `install.packages("rlibkriging")` ([CRAN](https://cran.r-project.org/package=rlibkriging)) |
| Julia | `Pkg.add(url="https://github.com/libKriging/JLibKriging.jl")` |
| Octave | archive of the [releases](https://github.com/libKriging/libKriging/releases) |
| Matlab | see the [instructions](https://github.com/libKriging/libKriging#mlibkriging-for-octave-and-matlab) |
| C++ | archive of the [releases](https://github.com/libKriging/libKriging/releases), or [compilation](https://github.com/libKriging/libKriging#compilation) |

Linux, macOS and Windows are supported. Until version 2.0.0 is published, PyPI and CRAN provide version 1: the packages of version 2 are those of the [2.0.0 pre-releases](https://github.com/libKriging/libKriging/releases). To upgrade, see the [migration guide](https://github.com/libKriging/libKriging/blob/master/docs/Migration-2.0.md).
