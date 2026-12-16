"""Cho phép các phép thử trong thư mục này import module ở code/ch6."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
