# Exercício 14 – Unpacking com * e retorno

# def montar_confronto (time_a: str,
#                       time_b: str):
#     print(f"Confronto: {time_a} X {time_b}")


# times = ["Brasil", "Argentina"]
# confronto = montar_confronto(*times)
# print(confronto)

# Exercício 15 – Unpacking com * e valores padrão


def calcular_media (nota1: float, nota2: float, nota3: float, bonus=0) -> float:
    media = (nota1 + nota2 + nota3) / 3
    media_bonus = media + bonus
    return (media_bonus)

notas1 = [8.5, 7.0, 9.5]

resultado = calcular_media(*notas1)
print(resultado)

resultado_bonus= calcular_media(*notas1, bonus=1)
print(resultado_bonus)

notas2 = [8.5, 7.0, 9.5, 10.0]
resultado2 = calcular_media(*notas2)
print(resultado2)

# Observe o comportamento e explique por que o quarto valor deixa de representar uma nota e passa a ocupar o parâmetro bonus.