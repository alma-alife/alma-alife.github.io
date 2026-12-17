# ALMA: Artificial Life Method Assessment

Data, script and interactive assessment accompanying
Frischknecht-Gruber, Senn, Reif and Fischer, "ALMA: Artificial Life Method Assessment for Practitioners and Researchers", Frontiers in Complex Systems (submitted 2026).

## Interactive assessment

Open `index.html` (served through GitHub Pages) and state what is known about the problem. The page runs the unmodified `data/alife_filter.py` in the browser through Pyodide, so results are identical to the command line. The start page offers the worked example of the paper (run A, generation role). Run B, generation and diversity after reformulation, is in `examples/example_adas_div.json` and can be loaded through the expert view JSON or the command line.

## Files

| Path | Content |
|---|---|
| `data/case_data.csv` | 21 applied cases on 54 properties, with page references in `provenance_notes` (Supplementary Data Sheet 1) |
| `data/family_properties.csv` | Nine families on the 33 indicators, conditions marked [S] stated in the literature or [O] derived (Supplementary Table S3) |
| `data/roles.csv` | Role levels per family: P primary, S supported, C conditional (Table 3) |
| `data/suitability.csv` | Role-specific conditions per family: requirement or caution, concerning problem or representation (Table 6) |
| `data/alife_filter.py` | The assessment, no dependencies beyond the Python standard library |
| `examples/` | Answers of the worked example, runs A and B |

## Command line

```
python data/alife_filter.py examples/example_adas.json
python data/alife_filter.py --check
```

The first prints family-role status, feasibility notes, nearest cases and combinations. The second runs the internal consistency check reported in the paper (every case satisfies its own family and primary role, mean 2.4 compatible families per case).

## Answers file

A JSON object mapping indicator names (column names of `case_data.csv`) to values from the value sets of Table 4, optionally with `"roles"`, a list of OPT, DIV, EXP, DEC, GEN, CMP. Indicators left out are reported as not assessed.

## Licence

Data and text CC BY 4.0, code MIT. Cite the paper when using the data or the assessment.
