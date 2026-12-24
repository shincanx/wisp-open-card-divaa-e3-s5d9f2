"""DIVAA at The Wisp Open — night-links golf card entry.

Runs tools/draw_card.py (stdlib only) which reads the real byte size of
each of the ten hole programs in holes/ (593 bytes in total) and renders
the scorecard to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
"""
import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "draw_card", os.path.join(_here, "tools", "draw_card.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
main = _mod.main

if __name__ == "__main__":
    main()
