#!/usr/bin/env python3
#
# SPDX-License-Identifier: Apache-2.0
#
# Regenerate proprietary makefiles using the LineageOS Python extract utils.

import runpy
import sys
from pathlib import Path

tree = Path(__file__).resolve().parent
android_root = tree.parents[2]
sys.path.insert(0, str(android_root / "tools" / "extract-utils"))
extractor = tree / "extract-files.py"
sys.argv = [str(extractor), "--regenerate_makefiles"]
runpy.run_path(str(extractor), run_name="__main__")
