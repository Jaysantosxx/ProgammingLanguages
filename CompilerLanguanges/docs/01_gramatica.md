# Parte 1: Definição da Mini Linguagem

## 1.1 Gramática Formal (BNF)

```
program      ::= stmt* EOF

stmt         ::= var_decl
               | assignment
               | while_stmt

var_decl     ::= "var" IDENT "=" expr ";"

assignment   ::= IDENT "=" expr ";"

while_stmt   ::= "while" "(" condition ")" "{" stmt* "}"

condition    ::= expr rel_op expr

rel_op       ::= ">" | "<" | ">=" | "<=" | "==" | "!="

expr         ::= term ( ( "+" | "-" ) term )*

term         ::= factor ( "*" factor )*

factor       ::= NUMBER
               | IDENT
               | "(" expr ")"

NUMBER       ::= [0-9]+
IDENT        ::= [a-zA-Z_][a-zA-Z0-9_]*
```

---

## 1.2 Tokens Reconhecidos

| Token     | Padrão / Palavras                        |
|-----------|------------------------------------------|
| Palavra-chave | `var`, `while`                       |
| Identificador | `[a-zA-Z_][a-zA-Z0-9_]*`            |
| Literal inteiro | `[0-9]+`                           |
| Aritmética   | `+`  `-`  `*`                         |
| Relacional   | `>`  `<`  `>=`  `<=`  `==`  `!=`     |
| Pontuação    | `=`  `;`  `{`  `}`  `(`  `)`         |
| Comentário   | `// …` (ignorado pelo lexer)           |

---

## 1.3 Exemplos de Programas Válidos

```
var a = 3;
var b = 5;
var c = a + b;

while (c > 0) {
    c = c - 1;
}
```

```
var x = 2;
var y = 4;
var produto = x * y;

while (produto > 0) {
    produto = produto - 2;
}
```

---

## 1.4 Limitações em relação a uma Linguagem Real

| Aspecto                    | Mini Linguagem            | Linguagem Real (ex.: C/Java)                   |
|----------------------------|---------------------------|------------------------------------------------|
| **Tipos de dados**         | Apenas inteiros (int)     | int, float, double, string, bool, arrays, etc. |
| **Operadores**             | `+`, `-`, `*` apenas      | `/`, `%`, bitwise, lógicos, unários            |
| **Estruturas de controle** | Somente `while`           | `if/else`, `for`, `do-while`, `switch/case`    |
| **Funções/Procedimentos**  | Não suportadas            | Funções com parâmetros, retorno, recursão      |
| **Escopo de variáveis**    | Global plano              | Local, global, closures, namespaces            |
| **Entrada/Saída**          | Nenhuma                   | `printf`, `scanf`, arquivos, streams           |
| **Arrays / Ponteiros**     | Não suportados            | Arrays, ponteiros, referências                 |
| **Expressões booleanas**   | Apenas na condição do while | `&&`, `\|\|`, `!`, expressões booleanas livres |
| **Strings**                | Não suportadas            | Tipo nativo com operações                      |
| **Verificação de tipos**   | Nenhuma                   | Tipagem estática/dinâmica                      |
| **Divisão**                | Não suportada             | Operador `/` com semântica definida            |
| **Overflow/Underflow**     | Sem tratamento            | Lançam exceções ou têm comportamento definido  |
| **Módulos/Imports**        | Não existem               | Sistema de módulos, bibliotecas                |
| **Struct / Classes**       | Não existem               | Tipos compostos, orientação a objetos          |