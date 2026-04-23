def generar_codigo_c(bloques):
    codigo = "#include <stdio.h>\nint main(){\n"
    for b in bloques:
        if b.tipo == "print":
            codigo += f'    printf("{b.contenido}\\n");\n'
        elif b.tipo == "assign":
            var, val = b.contenido.split("=")
            codigo += f'    int {var.strip()} = {val.strip()};\n'
        elif b.tipo == "if":
            codigo += f'    if({b.contenido}){{\n        printf("Condición verdadera\\n");\n    }}\n'
        elif b.tipo == "while":
            codigo += f'    while({b.contenido}){{\n        printf("Iteración\\n");\n        break;\n    }}\n'
    codigo += "    return 0;\n}"
    return codigo

def generar_codigo_asm(bloques):
    codigo = "section .data\n"
    for i, b in enumerate(bloques):
        if b.tipo == "print":
            codigo += f'    msg{i} db "{b.contenido}",0\n'
    codigo += "\nsection .text\nglobal _start\n_start:\n"
    for i, b in enumerate(bloques):
        codigo += f"    ; {b.tipo} {b.contenido}\n"
    codigo += "    ; terminar programa\n"
    return codigo
