#!/usr/bin/env python3
"""
Test runner for patent analytics
"""

import sys
import subprocess
from pathlib import Path


def run_tests():
    """執行所有測試"""
    print("Running patent analytics tests...")
    
    # 檢查是否安裝了pytest
    try:
        import pytest
    except ImportError:
        print("pytest not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pytest", "requests-mock"])
    
    # 執行測試
    test_dir = Path(__file__).parent / "tests"
    result = subprocess.run([sys.executable, "-m", "pytest", str(test_dir), "-v"])
    
    return result.returncode == 0


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1) 