# Mano Assembler

A two-pass assembler for Mano's Basic Computer, written in Python 3 for my CSE214 (Computer Organization) course. It uses only the standard library.

Mano's Basic Computer is the simple teaching computer from M. Morris Mano's *Computer System Architecture*. It has 4096 words of 16 bits each, one accumulator (AC), and a small instruction set made of memory-reference, register, and input/output instructions.

## What the assembler does

- **Pass 1** reads the program and builds the symbol table. It tracks the location counter and records the address of every label.
- **Pass 2** translates each line to a 16-bit machine word, using the symbol table to fill in addresses.
- Pseudo-instructions: `ORG` (set the location counter, number in hex), `DEC` (decimal number, negatives stored in two's complement), `HEX` (hex number), and `END`.
- Memory-reference instructions: AND, ADD, LDA, STA, BUN, BSA, ISZ. Opcode goes in bits 12-14.
- Indirect addressing: add `I` after the address (for example `ADD PTR I`) and bit 15 is set.
- Non-memory-reference instructions: the register instructions (CLA, CLE, CMA, CME, CIR, CIL, INC, SPA, SNA, SZA, SZE, HLT) and the I/O instructions (INP, OUT, SKI, SKO, ION, IOF).
- Errors it reports: duplicate labels, undefined symbols, unknown instructions, and a missing `END`.

## How to run

```
python3 assembler.py
```

Then type the file name when it asks, for example `examples/subtract.asm`.

## Sample output

Running it on `examples/subtract.asm` (DIF = MIN - SUB):

```
Enter the assembly file name: examples/subtract.asm
Symbol Table
Symbol  Address
MIN     106
SUB     107
DIF     108

Loc  Hex   Binary            Instruction
100  2107  0010000100000111        LDA SUB
101  7200  0111001000000000        CMA
102  7020  0111000000100000        INC
103  1106  0001000100000110        ADD MIN
104  3108  0011000100001000        STA DIF
105  7001  0111000000000001        HLT
106  0053  0000000001010011  MIN,  DEC 83
107  FFE9  1111111111101001  SUB,  DEC -23
108  0000  0000000000000000  DIF,  HEX 0
```

83 - (-23) = 106, which is 0x006A once the program runs and stores the result in DIF. SUB is stored as 0xFFE9, which is -23 in two's complement.

## Files

- `assembler.py` - the assembler
- `examples/subtract.asm` - subtract two numbers
- `examples/accumulate_100.asm` - add up 100 operands stored from 0x150
