# Tube Cutting Optimization

[Português (Brasil)](README.pt-BR.md) · [Automated checks](https://github.com/pedrodenadai29/tube-cutting-optimization/actions) · [Visual portfolio](https://github.com/pedrodenadai29/pedrodenadai29/blob/main/docs/portfolio-previews.md)

## Overview

Local Python command-line tool for allocating tube cuts by length and raw material, estimating leftover length and material waste, and producing a PDF cutting report.

## Features

- Manual stock-length, cut-length, quantity and material entry in millimeters.
- Sequential allocation grouped by material code, retaining a single material per tube.
- Leftover-length and estimated waste-weight reporting by material; generated PDF.

## Visual demonstration

The application produces local PDF reports. A reviewed synthetic report image is not yet included.

## Technology stack

Python, fpdf and a local material/weight dictionary.

## Installation and usage

Python 3.8+ as documented. Run:

```bash
python -m pip install -r requirements.txt
python Corte-de-Tubos.py
```

Press Enter on an empty length input to finish each entry stage. `Tubos-para-Cortar.xlsx` is a reference worksheet, not an automatically imported dataset. The PDF is saved in the working directory as `Relatório_Corte_Tubos_DD-MM-YYYY.pdf`.

## Data, security and limitations

The current sequential heuristic is not proof of a globally optimal cutting plan. The material dictionary `materia_prima_pesos` defines weight per millimeter. The model reuses tube-length options without tracking stock quantities; unspecified materials have no estimated waste weight, and kerf/setup losses are not configurable. Review results before production use. Keep actual material data outside Git; older removed files are subject to history review.

## Project documentation

[Main script](Corte-de-Tubos.py) · [Reference worksheet](Tubos-para-Cortar.xlsx) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md)

The original Portuguese documentation is preserved in [README.pt-BR.md](README.pt-BR.md), including additional configuration details and limitations.
