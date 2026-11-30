; ============================================================
;  Mini-Linguagem → x86 Assembly (NASM, 32-bit, Linux)
;  Gerado automaticamente pelo Mini Compiler
; ============================================================

section .data
    a:  dd 3    
    b:  dd 5    
    c:  dd 8    

section .text
    global _start

_start:

    mov eax, 3
    mov [a], eax   
    mov eax, 5
    mov [b], eax   


    mov eax, [b]
    push eax            
    mov eax, [a]
    pop ebx             
    add eax, ebx        
    mov [c], eax  

while_start_1:
    ; cond: c > 0
    mov eax, [c]
    mov ebx, eax        
    mov eax, 0
    cmp ebx, eax        
    jle while_end_2  

    mov eax, 1
    push eax            
    mov eax, [c]
    pop ebx             
    sub eax, ebx        
    mov [c], eax   
    jmp while_start_1      
while_end_2:              
    mov eax, 1         
    xor ebx, ebx       
    int 0x80