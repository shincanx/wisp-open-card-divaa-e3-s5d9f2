"""DIVAA at The Wisp Open — night-links golf card entry.

Runs tools/draw_card.py (stdlib only) which reads the real byte size of
each of the ten hole programs in holes/ (593 bytes in total) and renders
the scorecard to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools.draw_card import main

if __name__ == "__main__":
    main()
