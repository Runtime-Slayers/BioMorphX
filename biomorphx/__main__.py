"""Allow running BioMorphX CLI via `python -m biomorphx`."""
from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
