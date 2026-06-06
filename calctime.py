def tempo_para_segundos(texto):
    partes = texto.strip().split(":")

    if len(partes) == 3:  # HH:MM:SS
        h, m, s = map(int, partes)
        return h * 3600 + m * 60 + s

    elif len(partes) == 2:  # MM:SS
        m, s = map(int, partes)
        return m * 60 + s

    elif len(partes) == 1:  # SS
        return int(partes[0])

    else:
        raise ValueError("Formato inválido")


def segundos_para_tempo(total):
    h = total // 3600
    m = (total % 3600) // 60
    s = total % 60
    return f"{h:02d}:{m:02d}:{s:02d}"


def main():
    total_segundos = 0

    print("=" * 50)
    print("CALCULADORA DE TEMPO")
    print("=" * 50)
    print("Formatos aceitos:")
    print("  01:30:44  (horas:minutos:segundos)")
    print("  13:09     (minutos:segundos)")
    print("  10        (segundos)")
    print("\nComandos:")
    print("  total  -> mostra o total")
    print("  reset  -> zera o acumulador")
    print("  sair   -> encerra")
    print("=" * 50)

    while True:
        entrada = input("\n> ").strip().lower()

        if entrada == "sair":
            break

        if entrada == "total":
            print(f"Total acumulado: {segundos_para_tempo(total_segundos)}")
            continue

        if entrada == "reset":
            total_segundos = 0
            print("Total zerado.")
            continue

        try:
            segundos = tempo_para_segundos(entrada)
            total_segundos += segundos

            print(
                f"Adicionado: {segundos_para_tempo(segundos)} | "
                f"Total: {segundos_para_tempo(total_segundos)}"
            )

        except ValueError:
            print("Formato inválido.")

    print(f"\nTotal final: {segundos_para_tempo(total_segundos)}")


if __name__ == "__main__":
    main()
