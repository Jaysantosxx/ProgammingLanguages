// ============================================================
//  Mini-Linguagem → Hack Assembly (Nand2Tetris)
//  Gerado automaticamente pelo Mini Compiler
// ============================================================

@3
D=A              
@a
M=D                  

@5
D=A             
@b
M=D                 

@a
D=M              
M=D              
@b
D=M             
@R14
D=M+D        
@c
M=D                 

(WHILE_START_1)
@c
D=M            
@R13
M=D                 
@0
D=A            
@R13
D=M-D               
@WHILE_END_2
D;JLE             

@c
D=M             
@R14
M=D             
@1
D=A             
@R14
D=M-D       
@c
M=D                
@WHILE_START_1
0;JMP                
(WHILE_END_2)          

// fim do programa (loop infinito) 
(END)
@END
0;JMP