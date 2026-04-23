import subprocess

def ejecutar_c(codigo):
    with open("programa.c", "w") as f:
        f.write(codigo)
    try:
        subprocess.run(["gcc", "programa.c", "-o", "programa"], check=True)
        resultado = subprocess.run(["./programa"], capture_output=True, text=True)
        return resultado.stdout
    except Exception as e:
        return f"Error al compilar/ejecutar: {e}"
