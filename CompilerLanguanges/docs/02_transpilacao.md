# Parte 2: Transpiração para Assembler

## 2.1 Programa de Entrada (Mini Linguagem)

```
var a = 3;
var b = 5;
var c = a + b;

while (c > 0) {
    c = c - 1;
}
```

---

## 2.2 Saída x86 — Anotada e Explicada

### 2.2.1 Inicialização de Variáveis na Memória

As variáveis são alocadas na **seção `.data`** como inteiros de 32 bits (`dd`):

```nasm
section .data
    a:  dd 3    ; int a = 3
    b:  dd 5    ; int b = 5
    c:  dd 8    ; int c = 8  ← valor inicial calculado estaticamente (3+5)
```

Em tempo de execução, o valor final também é carregado via instruções:

```nasm
; var a = 3
mov eax, 3
mov [a], eax        ; RAM[a] ← 3

; var b = 5
mov eax, 5
mov [b], eax        ; RAM[b] ← 5
```

---

### 2.2.2 Operação Aritmética: `c = a + b`

A expressão `a + b` é avaliada usando a pilha e os registradores `EAX`/`EBX`:

```nasm
; var c = a + b
mov eax, [b]        ; EAX ← b  (avalia operando direito primeiro)
push eax            ; empilha right na pilha

mov eax, [a]        ; EAX ← a  (avalia operando esquerdo)
pop ebx             ; EBX ← right (desempilha)

add eax, ebx        ; EAX = a + b  ← resultado
mov [c], eax        ; c ← EAX
```

**Convenção adotada:**
- `EAX` sempre carrega o resultado de uma expressão.
- `EBX` é o registrador temporário para o segundo operando.
- A **pilha** é usada para preservar valores intermediários em expressões compostas.

---

### 2.2.3 Controle de Fluxo: `while (c > 0)`

O loop `while` é compilado usando dois labels e um salto condicional + incondicional:

```nasm
; === while (c > 0) ===
while_start_1:
    ; --- avalia a condição: c > 0 ---
    mov eax, [c]        ; EAX ← c
    mov ebx, eax        ; EBX ← c  (left)

    mov eax, 0          ; EAX ← 0  (right)
    cmp ebx, eax        ; CMP: compara c com 0  (sets flags)

    jle while_end_2     ; salta para o fim SE c <= 0  (condição falsa)

    ; --- corpo do while: c = c - 1 ---
    mov eax, 1
    push eax            ; empilha 1

    mov eax, [c]        ; EAX ← c
    pop ebx             ; EBX ← 1

    sub eax, ebx        ; EAX = c - 1
    mov [c], eax        ; c ← c - 1

    jmp while_start_1   ; volta incondicionalmente ao topo

while_end_2:            ; label de saída do while
```

**Estratégia de compilação do while:**

| Componente          | Implementação x86                          |
|---------------------|--------------------------------------------|
| Rótulo de entrada   | `while_start_N:`                           |
| Teste da condição   | `CMP` + `Jxx` (salto para o fim se falsa)  |
| Corpo               | instruções normais                         |
| Retorno ao início   | `JMP while_start_N`                        |
| Rótulo de saída     | `while_end_N:`                             |

**Mapeamento de operadores relacionais para saltos inversos:**

| Condição Mini Linguagem | Instrução de saída (condição FALSA) |
|-------------------------|--------------------------------------|
| `>`                     | `jle`                                |
| `<`                     | `jge`                                |
| `>=`                    | `jl`                                 |
| `<=`                    | `jg`                                 |
| `==`                    | `jne`                                |
| `!=`                    | `je`                                 |

---

### 2.2.4 Arquivo x86 Completo Gerado

Ver: `output/programa_x86.asm`

---

## 2.3 Saída Hack Assembly (Nand2Tetris) — Anotada

### Diferenças da Arquitetura Hack

| Aspecto              | x86                        | Hack (Nand2Tetris)          |
|----------------------|----------------------------|-----------------------------|
| Registradores        | EAX, EBX, etc.             | A (endereço), D (dados), M  |
| Acesso à memória     | `mov eax, [var]`           | `@var` + `D=M`              |
| Constantes           | `mov eax, 5`               | `@5` + `D=A`                |
| Salto incondicional  | `jmp label`                | `@label` + `0;JMP`          |
| Salto condicional    | `jle label`                | `@label` + `D;JLE`          |
| Multiplicação        | `imul eax, ebx`            | Sub-rotina por adição        |

### Trecho da Inicialização

```hack
// var a = 3
@3
D=A              // D = 3
@a
M=D              // a = D

// var b = 5
@5
D=A              // D = 5
@b
M=D              // b = D

// var c = a + b
@b
D=M              // D = b (right)
@R14
M=D              // R14 = right
@a
D=M              // D = a (left)
@R14
D=M+D            // D = a + b
@c
M=D              // c = D
```

### Trecho do While

```hack
// === while (c > 0) ===
(WHILE_START_1)
    @c
    D=M              // D = c
    @R13
    M=D              // R13 = c
    @0
    D=A              // D = 0
    @R13
    D=M-D            // D = c - 0
    @WHILE_END_2
    D;JLE            // sai se c <= 0

    // c = c - 1
    @1
    D=A
    @R14
    M=D
    @c
    D=M
    @R14
    D=M-D            // D = c - 1
    @c
    M=D

@WHILE_START_1
0;JMP                // volta ao topo
(WHILE_END_2)
```

### Arquivo Hack Completo Gerado

Ver: `output/programa_hack.asm`

---

## 2.4 Trace de Execução (Simulação Manual)

Partindo do estado inicial `a=3, b=5, c=8`:

| Iteração | c antes | Condição `c > 0` | c depois |
|----------|---------|-------------------|----------|
| 1        | 8       | ✓ verdadeira      | 7        |
| 2        | 7       | ✓ verdadeira      | 6        |
| 3        | 6       | ✓ verdadeira      | 5        |
| 4        | 5       | ✓ verdadeira      | 4        |
| 5        | 4       | ✓ verdadeira      | 3        |
| 6        | 3       | ✓ verdadeira      | 2        |
| 7        | 2       | ✓ verdadeira      | 1        |
| 8        | 1       | ✓ verdadeira      | 0        |
| 9        | 0       | ✗ falsa → sai     | —        |

Estado final: `a=3, b=5, c=0`.