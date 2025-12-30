#!/usr/bin/env python3
"""
Root pytest configuration
"""
import sys
from pathlib import Path

# Add src directories to path for imports
root_dir = Path(__file__).parent
src_dir = root_dir / "src"
data_gen_dir = src_dir / "data_generation"

sys.path.insert(0, str(src_dir))
sys.path.insert(0, str(data_gen_dir))
