# ChipletArch

Educational Python architecture reference model.

## Architecture and algorithm

Payload plus header → serialization → fixed link delay

```text
Payload plus header → serialization → fixed link delay
```

## Run locally

Python 3.10 or newer; standard library only.

```bash
git clone https://github.com/Skanda-Mandya-Kumar/ChipletArch.git
cd ChipletArch
python demo.py
python -m unittest discover -v
```

## Files and configuration

- model.py: simulation API; parameters are passed through constructors or functions.
- demo.py: example workload; modify its arguments to explore the model.
- test_model.py: deterministic reference test.
- docs/architecture.md: planned broader design.
- .github/workflows/tests.yml: CI test configuration.

## Scope and limitations

Abstract link, not UCIe compliance. No benchmarking or hardware validation is claimed. Broader architecture features are planned, not implemented.
