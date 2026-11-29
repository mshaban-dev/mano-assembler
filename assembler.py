# Two-Pass Assembler for Mano's Basic Computer
# CSE 214 - Computer Organization

# ---------------- Tables ----------------

# Memory-Reference Instructions (MRI): name -> opcode
MRI = {"AND": 0, "ADD": 1, "LDA": 2, "STA": 3, "BUN": 4, "BSA": 5, "ISZ": 6}

# Non-MRI (register + input/output): name -> full 16-bit code
NON_MRI = {
    "CLA": 0x7800, "CLE": 0x7400, "CMA": 0x7200, "CME": 0x7100,
    "CIR": 0x7080, "CIL": 0x7040, "INC": 0x7020, "SPA": 0x7010,
    "SNA": 0x7008, "SZA": 0x7004, "SZE": 0x7002, "HLT": 0x7001,
    "INP": 0xF800, "OUT": 0xF400, "SKI": 0xF200, "SKO": 0xF100,
    "ION": 0xF080, "IOF": 0xF040,
}

errors = []


def error(message):
    print("Error:", message)
    errors.append(message)


# ---------------- Read the file ----------------
# Each line becomes: [line number, label, list of words]
def read_program(file_name):
    program = []
    number = 0
    with open(file_name) as f:
        for line in f:
            number = number + 1
            line = line.split("/")[0]          # remove the comment
            line = line.strip().upper()
            if line == "":                      # empty line -> skip
                continue
            label = ""
            if "," in line:                     # "LOP, ADD PTR I"
                label, line = line.split(",")
                label = label.strip()
            words = line.split()                # ["ADD", "PTR", "I"]
            program.append([number, label, words])
    return program


# ---------------- Pass 1: build the symbol table ----------------
def first_pass(program):
    symbol_table = {}
    lc = 0
    for number, label, words in program:
        if label != "":
            if label in symbol_table:
                error(f"line {number}: label {label} is defined twice")
            symbol_table[label] = lc
        if len(words) == 0:                     # label alone on its line
            continue
        if words[0] == "ORG":
            lc = int(words[1], 16)              # ORG number is hex
            continue
        if words[0] == "END":
            return symbol_table
        lc = lc + 1
    error("END is missing")
    return symbol_table


# ---------------- Pass 2: translate to machine code ----------------
def second_pass(program, symbol_table):
    output = []                                 # each item: [address, code, label, words]
    lc = 0
    for number, label, words in program:
        if len(words) == 0:                     # label alone on its line
            continue
        name = words[0]

        if name == "ORG":
            lc = int(words[1], 16)
            continue
        elif name == "END":
            break
        elif name == "DEC":
            code = int(words[1])
            if code < 0:
                code = code + 65536             # two's complement in 16 bits
        elif name == "HEX":
            code = int(words[1], 16)
        elif name in MRI:
            symbol = words[1]
            if symbol in symbol_table:
                address = symbol_table[symbol]
            else:
                error(f"line {number}: symbol {symbol} is not defined")
                address = 0
            code = MRI[name] * 0x1000 + address   # opcode goes to bits 12-14
            if len(words) == 3 and words[2] == "I":
                code = code + 0x8000            # indirect: bit 15 = 1
        elif name in NON_MRI:
            code = NON_MRI[name]
        else:
            error(f"line {number}: unknown instruction {name}")
            code = 0

        output.append([lc, code, label, words])
        lc = lc + 1
    return output


# ---------------- Print the results ----------------
def print_results(symbol_table, output):
    print("Symbol Table")
    print("Symbol  Address")
    for symbol in symbol_table:
        print(f"{symbol:<7} {symbol_table[symbol]:03X}")

    print()
    print("Loc  Hex   Binary            Instruction")
    for address, code, label, words in output:
        if label != "":
            label = label + ","
        print(f"{address:03X}  {code:04X}  {code:016b}  {label:<5} {' '.join(words)}")


# ---------------- Main ----------------
file_name = input("Enter the assembly file name: ")
program = read_program(file_name)
symbol_table = first_pass(program)
output = second_pass(program, symbol_table)

if len(errors) > 0:
    print(len(errors), "error(s) found. Fix them and try again.")
else:
    print_results(symbol_table, output)
