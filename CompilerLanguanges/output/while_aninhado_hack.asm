// ============================================================
//  Mini-Linguagem → Hack Assembly (Nand2Tetris)
//  Gerado automaticamente pelo Mini Compiler
// ============================================================

@3
D=A              
@i
M=D                  

// var j = <expr>
@2
D=A              
@j
M=D                  

@0
D=A              
@soma
M=D                  

(WHILE_START_1)
@i
D=M              
@R13
M=D                  
@0
D=A              
@R13
D=M-D               
@WHILE_END_2
D;JLE             

@2
D=A              
@j
M=D                  

(WHILE_START_3)
@j
D=M              
@R13
M=D                  
@0
D=A             
@R13
D=M-D               
@WHILE_END_4
D;JLE            

@soma
D=M              
@R14
M=D              
@i
D=M              
@R14
D=M+D        
@soma
M=D                  

@j
D=M              
@R14
M=D              
@1
D=A             
@R14
D=M-D       
@j
M=D                 
@WHILE_START_3
0;JMP                
(WHILE_END_4)         

@i
D=M              
@R14
M=D              
@1
D=A              
@R14
D=M-D        
@i
M=D                  
@WHILE_START_1
0;JMP                
(WHILE_END_2)          

// fim do programa (loop infinito) 
(END)
@END
0;JMP