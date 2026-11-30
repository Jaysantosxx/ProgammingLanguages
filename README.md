# MiniLang Forge

### Um compilador didático que transforma código simples em Assembly

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Targets](https://img.shields.io/badge/Targets-x86%20%7C%20Hack-6F42C1)](#arquitetura-do-compilador)
[![Status](https://img.shields.io/badge/Status-Concluído-2EA44F)](#)
[![License](https://img.shields.io/badge/License-Não%20informada-lightgrey)](#)

**MiniLang Forge** é um compilador de ponta a ponta desenvolvido em Python. Ele lê uma linguagem imperativa própria, cria uma Árvore Sintática Abstrata (AST), valida a sintaxe e gera código Assembly para duas arquiteturas distintas:

- **x86 NASM 32-bit**
- **Hack Assembly, Nand2Tetris**

O projeto demonstra, na prática, os principais fundamentos de construção de compiladores: análise léxica, análise sintática, modelagem de AST e geração de código de baixo nível.

---

### Principais diferenciais

- Pipeline completo de compilação em apenas uma biblioteca padrão Python
- CLI simples, com visualização opcional da AST
- Dois backends independentes para arquiteturas diferentes
- Suporte a variáveis, expressões aritméticas, condições e loops `while`
- Geração de arquivos `.asm` prontos para inspeção
- Código organizado em módulos com responsabilidades separadas

---
## 🛠️ Tecnologias e Conceitos Aplicados

| Domínio de Engenharia | Tecnologias & Conceitos | Descrição Técnica |
| :--- | :--- | :--- |
| **🧠 Linguagem & Core** | ![Python](https://img.shields.io/badge/Python_3-3776AB?style=flat-square&logo=python&logoColor=white) | Base do compilador / interpretador e da suíte de ferramentas. |
| **💻 Interface & CLI** | `argparse` | Interface de linha de comando robusta e amigável para parâmetros. |
| **⚙️ Compilador (Front-end)** | **Lexer**, **Parser Recursivo**, **AST** | Análise léxica, construção de árvore sintática abstrata e gramática. |
| **⚙️ Compilador (Back-end)** | **Geração de Código** (x86 & Hack) | Tradução da AST para código de máquina alvo e arquiteturas de hardware. |
| **🖥️ Arquiteturas de Baixo Nível** | ![NASM](https://img.shields.io/badge/NASM-32bit-orange?style=flat-square) **Nand2Tetris** | Emulação de hardware, montagem e mapeamento de registradores. |
| **🏗️ Estruturas & Lógica** | **Pilha**, **Labels**, **Saltos (Jumps)** | Gerenciamento de escopo, fluxo de controle e pilha de execução. |
## Arquitetura do compilador

### Pipeline

<img width="1123" height="360" alt="image" src="https://github.com/user-attachments/assets/c944daf6-97a0-4951-aff6-5e86de808e9e" />

### Estrutura do projeto

```text
CompilerLanguanges/
├── compile.py
├── src/
│   ├── lexer.py
│   ├── parser.py
│   ├── ast_nodes.py
│   ├── codegen_x86.py
│   └── codegen_hack.py
├── examples/
│   ├── programa.mini
│   ├── multiplicacao.mini
│   └── while_aninhado.mini
├── output/
│   ├── programa_x86.asm
│   ├── programa_hack.asm
│   └── multiplicacao_x86.asm
└── docs/
    ├── 01_gramatica.md
    └── 02_transpilacao.md
```

---

## Mini linguagem

Exemplo de programa válido:

```text
var a = 3;
var b = 5;
var c = a + b;

while (c > 0) {
    c = c - 1;
}
```

### Recursos suportados

- Declaração de variáveis inteiras com `var`
- Atribuição de valores
- Operadores aritméticos: `+`, `-`, `*`
- Operadores relacionais: `>`, `<`, `>=`, `<=`, `==`, `!=`
- Estruturas `while` com suporte a aninhamento
- Comentários de linha com `//`
- Expressões entre parênteses

---

## Como executar

### Pré-requisitos

- Python 3.8 ou superior
- Nenhuma dependência externa

### 1. Acesse a pasta do projeto

```bash
cd CompilerLanguanges
```

### 2. Gere Assembly x86

```bash
python compile.py examples/programa.mini --target x86
```

### 3. Gere Assembly Hack

```bash
python compile.py examples/programa.mini --target hack
```

### 4. Salve o resultado em um arquivo

```bash
python compile.py examples/programa.mini --target x86 --out output/meu_programa.asm
```

### 5. Inspecione a AST

```bash
python compile.py examples/programa.mini --target hack --ast
```

---

## Exemplos disponíveis

| Arquivo | Demonstra |
|---|---|
| `examples/programa.mini` | Declarações, expressão aritmética e loop |
| `examples/multiplicacao.mini` | Operação de multiplicação |
| `examples/while_aninhado.mini` | Estrutura `while` dentro de outro `while` |

Os Assembly gerados estão armazenados na pasta [`output/`](output/).

---

## Funcionamento técnico

### Front-end

- O **lexer** identifica palavras-chave, identificadores, números, operadores e pontuação.
- O **parser** aplica a gramática da linguagem e cria nós da AST.
- Erros léxicos e sintáticos são capturados e apresentados no terminal.

### Back-end x86

O gerador NASM:

- Aloca variáveis na seção `.data`
- Usa registradores `EAX` e `EBX`
- Usa a pilha para preservar operandos intermediários
- Traduz condições para instruções `CMP` e saltos condicionais
- Cria labels exclusivos para cada loop

### Back-end Hack

O gerador Hack:

- Representa variáveis como símbolos da memória
- Usa `A`, `D` e `M` conforme a arquitetura Nand2Tetris
- Utiliza registradores temporários `R13` e `R14`
- Implementa multiplicação por meio de adição repetida
- Gera labels e saltos para controle de fluxo

---

## Documentação técnica

- [Gramática e limitações da linguagem](docs/01_gramatica.md)
- [Transpiração para Assembly com exemplos](docs/02_transpilacao.md)

---

## Sobre o projeto

Este repositório foi criado para consolidar conhecimentos em:

- Construção de linguagens e compiladores
- Organização de projetos em Python
- Arquiteturas de processadores
- Assembly e gerenciamento de baixo nível
- Desenvolvimento de ferramentas de linha de comando

Desenvolvido por [Jayana Santos](https://github.com/Jaysantosxx).
