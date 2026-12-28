# Mars atmospheric entry · InSight

**Research question**  
How closely can a simple atmospheric entry model reproduce InSight's deceleration, and when does estimated convective heating peak relative to deceleration?

## Project status

Initial setup. The flight analysis and numerical model are still to be developed.

## Getting started

1. Follow the [data instructions](data/README.md) to download both files.
2. In a terminal opened at the top of this repository, run `python3 src/check_data.py`.
3. Run `python3 -m unittest discover -s tests` to check the setup.

The checks only use the Python standard library. To prepare a Python environment for analysis on macOS, run these commands in the same terminal.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Repository layout

| Folder | Contents |
| --- | --- |
| [data](data/) | NASA archive instructions and local downloads |
| [src](src/) | Python scripts, starting with the data check |
| [tests](tests/) | Automated tests |
| [figures](figures/) | Exported plots |
| [report](report/) | Research notes and technical report |

## First analysis

Use the XML label to identify units and missing values. Plot altitude against elapsed time, then add speed and atmospheric density. Distinguish measured signals, reconstructed quantities and model predictions in plot captions.
