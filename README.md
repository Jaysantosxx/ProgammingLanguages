<div align="center">

#  MiniLang Forge

**Um compilador didático de ponta a ponta que transforma código de alto nível em Assembly (x86 e Hack).**

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Targets](https://img.shields.io/badge/Targets-x86_32bit%20%7C%20Hack-6F42C1?style=for-the-badge)](#-arquitetura-do-compilador)
[![Status](https://img.shields.io/badge/Status-Concluído-2EA44F?style=for-the-badge)](#)
[![Architecture](https://img.shields.io/badge/Design-Clean_Architecture-blueviolet?style=for-the-badge)](#-arquitetura-do-compilador)

<br/>

> *Desenvolvido para demonstrar domínio prático nos fundamentos de ciência da computação: design de compiladores, análise sintática, modelagem de Árvores Sintáticas Abstratas (AST) e geração de código de máquina.*

</div>

---

##  Por que este projeto importa? 

O **MiniLang Forge** não é apenas um script de automação; é a implementação de um **compilador completo** escrito em Python puro. O projeto comprova competências avançadas em:
:envelope: **Construção de Front-end de Compiladores:** Desenvolvimento de um *Lexer*, *Parser Recursivo* e geração de Árvore Sintática Abstrata (AST).

:envelope: **Geração de Código de Baixo Nível (Back-end):** Tradução otimizada de nós da AST para múltiplas arquiteturas de hardware (`x86 32-bit NASM` e a arquitetura educacional `Hack` da suíte *Nand2Tetris*).

:envelope: **Gerenciamento de Recursos & Lógica:** Manipulação rigorosa de pilha (*stack*), registradores (`EAX`, `EBX`, `A`, `D`, `M`), *labels* dinâmicos e controle de fluxo de saltos condicionais (*jumps*).

---

## Tecnologias e Conceitos Aplicados

| Domínio de Engenharia | Tecnologias & Conceitos | Descrição Técnica |
| :--- | :--- | :--- |
| **Linguagem & Core** | ![Python](https://img.shields.io/badge/Python_3-3776AB?style=flat-square&logo=python&logoColor=white) | Linguagem base para toda a lógica do compilador, sem dependências externas. |
| **Interface & CLI** | `argparse` | Interface de linha de comando robusta, flexível e intuitiva. |
| **Compilador (Front-end)** | **Lexer**, **Parser Recursivo**, **AST** | Análise léxica, verificação gramatical e estruturação de nós sintáticos. |
| **Compilador (Back-end)** | **Geração de Código** (x86 & Hack) | Tradução estruturada para múltiplos alvos de hardware independentes. |
| **Arquiteturas de Baixo Nível** | ![NASM](https://img.shields.io/badge/NASM-32bit-orange?style=flat-square) **Nand2Tetris (Hack)** | Emulação de arquiteturas reais e teóricas de processadores. |
| **Estruturas & Lógica** | **Pilha**, **Registradores**, **Labels & Jumps** | Gerenciamento de escopo, fluxo de controle e resolução de saltos condicionais. |

---

##  Arquitetura do Compilador

### 🔄 Pipeline de Execução

<p align="center">
  <img width="900" alt="Diagrama do Pipeline" src="https://github.com/user-attachments/assets/c944daf6-97a0-4951-aff6-5e86de808e9e" />
</p>

###  Estrutura Modular do Repositório

```text
CompilerLanguanges/
├── compile.py                      # Ponto de entrada (CLI do compilador)
├── src/
│   ├── lexer.py                    # Análise léxica (tokens)
│   ├── parser.py                   # Análise sintática (Parser recursivo & AST)
│   ├── ast_nodes.py                # Modelagem dos nós da árvore sintática
│   ├── codegen_x86.py              # Back-end para arquitetura x86 NASM 32-bit
│   └── codegen_hack.py             # Back-end para arquitetura Hack (Nand2Tetris)
├── examples/                       # Códigos de exemplo em MiniLang
│   ├── programa.mini
│   ├── multiplicacao.mini
│   └── while_aninhado.mini
├── output/                         # Arquivos .asm gerados após a compilação
└── docs/                           # Documentação técnica detalhada
    ├── 01_gramatica.md
    └── 02_transpilacao.md
```

---

##  A Mini Linguagem

O compilador dá suporte a uma linguagem imperativa estruturada. Veja um exemplo de código válido aceito pelo parser:

```text
var a = 3;
var b = 5;
var c = a + b;

while (c > 0) {
    c = c - 1;
}
```

###  Recursos Suportados

:outbox_tray: Declaração explícita de variáveis inteiras (`var`) e atribuição de valores.

:outbox_tray: Operadores aritméticos: soma (`+`), subtração (`-`) e multiplicação (`*`).

:outbox_tray: Operadores relacionais: `>`, `<`, `>=`, `<=`, `==`, `!=`.

:outbox_tray: Estruturas de controle de fluxo `while` com suporte total a aninhamento.

:outbox_tray: Comentários de linha (`//`) e suporte a expressões entre parênteses para precedência.

---

## Como Executar

### Pré-requisitos

:pushpin: **Python 3.8+** instalado no sistema.

:pushpin: Nenhuma biblioteca externa necessária (utiliza apenas a biblioteca padrão do Python).

### 1️⃣ Clonar o Repositório
```bash
cd CompilerLanguanges
```

### 2️⃣ Gerar Assembly x86 NASM
```bash
python compile.py examples/programa.mini --target x86
```

### 3️⃣ Gerar Assembly Hack (Nand2Tetris)
```bash
python compile.py examples/programa.mini --target hack
```

### 4️⃣ Salvar a Saída em um Destino Personalizado
```bash
python compile.py examples/programa.mini --target x86 --out output/meu_programa.asm
```

### 5️⃣ Inspecionar a Árvore Sintática (AST) no Terminal
```bash
python compile.py examples/programa.mini --target hack --ast
```

---

## Exemplos e Casos de Uso Disponíveis

| Arquivo de Exemplo | O que demonstra na prática |
| :--- | :--- |
| `examples/programa.mini` | Declaração de variáveis, expressões aritméticas básicas e loops condicionais. |
| `examples/multiplicacao.mini` | Tratamento de lógica multiplicativa de baixo nível. |
| `examples/while_aninhado.mini` | Capacidade do parser e geradores de lidar com escopos e loops aninhados complexos. |

*Os códigos Assembly resultantes ficam armazenados de forma organizada na pasta [`output/`](output/).*

---

## Sob o Capô: Detalhes Técnicos de Implementação

:blue_book: **Front-end:** O *lexer* varre o código caractere por caractere convertendo-os em tokens tipados. Em seguida, o *parser* consome esses tokens aplicando regras gramaticais por descida recursiva, gerando nós estruturados na AST. Erros de sintaxe ou léxicos são capturados e tratados de forma amigável no console.

:orange_book: **Back-end x86 (NASM):** Organiza variáveis na seção `.data`, mapeia registradores de uso geral como `EAX` e `EBX`, e utiliza a pilha para preservar resultados intermediários de operações. As condições e loops geram instruções `CMP` seguidas de saltos condicionais customizados com *labels* únicos.

:notebook: **Back-end Hack (Nand2Tetris):** Gerencia variáveis como endereços de memória simbólicos, utilizando os registradores dedicados `A`, `D`, `M` e registradores temporários auxiliares (`R13`, `R14`) para manter a integridade das operações e traduzir loops eficientemente.

---

## Documentação Técnica Aprofundada

Para mais detalhes sobre a especificação formal do projeto, acesse:

:telescope: [Gramática e limitações da linguagem](docs/01_gramatica.md)

:telescope: [Processo de transpiração para Assembly com exemplos detalhados](docs/02_transpilacao.md)

---

<div align="center">

Feito com ☕ e paixão por engenharia de software por **Jayana Santos**  
[GitHub (@Jaysantosxx)](https://github.com/Jaysantosxx) 

</div>
