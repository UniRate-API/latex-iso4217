# iso4217 — ISO 4217 currency codes for LaTeX

The `iso4217` package gives LaTeX documents the ISO 4217 currency list:
alphabetic code, currency name, numeric code and number of minor units.
It also prints amounts rounded and padded to the right number of decimals
for their currency:

```latex
\usepackage{iso4217}
\ISOcurrencyname{CHF}           % Swiss Franc
\ISOcurrencynumber{EUR}         % 978
\ISOcurrencyminorunits{KWD}     % 3
\ISOcurrencyamount{JPY}{1234.5} % 1235 JPY
\ISOcurrencyamount{KWD}{2.5}    % 2.500 KWD
```

The data is generated from ISO 4217 List One as published by SIX (the ISO
4217 maintenance agency), list of 2026-09-17, 178 currencies. The package
uses only the LaTeX kernel (2022-06-01 or newer) and works with pdfLaTeX,
XeLaTeX and LuaLaTeX. It holds reference data only and does not access the
network.

## Files

- `iso4217.sty` — the package
- `iso4217-data.tex` — the generated currency table, read by the package
- `iso4217-doc.tex`, `iso4217-doc.pdf` — documentation

## License

Copyright 2026 UniRate API (https://unirateapi.com). Distributed under the
LaTeX Project Public License 1.3c or later.

Source, generator script, tests and issues:
https://github.com/UniRate-API/latex-iso4217

## Development

`tools/gen.py` (Python standard library only) regenerates `iso4217-data.tex`
from the official `list-one.xml`. `tests/test-iso4217.tex` checks rounding,
padding and lookups; CI runs it on pdfLaTeX, LuaLaTeX and XeLaTeX.
