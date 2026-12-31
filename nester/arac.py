"""Compatibility entry point for pre-migration imports and commands. Use nester.tool for new code."""

from .tool import SURUM, __path__

if __name__ == "__main__":
    from .tool.__main__ import main

    raise SystemExit(main())
