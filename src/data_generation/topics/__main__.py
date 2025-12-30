#!/usr/bin/env python3
"""
Main entry point for running topics package as a module.
python -m topics で実行可能にする
"""

from . import print_statistics

if __name__ == "__main__":
    print_statistics()
