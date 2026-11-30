; ============================================================
;  Mini-Linguagem → x86 Assembly (NASM, 32-bit, Linux)
;  Gerado automaticamente pelo Mini Compiler
; ============================================================

section .data
    x:  dd 2    
    y:  dd 4    
    produto:  dd 8    

section .text
    global _start

_start:

    mov eax, 2
    mov [x], eax   

    mov eax, 4
    mov [y], eax   

    mov eax, [y]
    push eax            
    mov eax, [x]
    pop ebx             
    imul eax, ebx       
    mov [produto], eax   
while_start_1:
    ; cond: produto > 0
    mov eax, [produto]
    mov ebx, eax        
    mov eax, 0
    cmp ebx, eax      
    jle while_end_2  

    mov eax, 2
    push eax            
    mov eax, [produto]
    pop ebx            
    sub eax, ebx       
    mov [produto], eax   
    jmp while_start_1      
while_end_2:               
    mov eax, 1         
    xor ebx, ebx       
    int 0x80