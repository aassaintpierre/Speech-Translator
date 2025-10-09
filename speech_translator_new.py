#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Speech Translation Pipeline - Main Script
Refactored version using the new architecture
"""

import os
import sys
import logging
from pathlib import Path

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from s2s_pipeline import main

if __name__ == "__main__":
    main()

