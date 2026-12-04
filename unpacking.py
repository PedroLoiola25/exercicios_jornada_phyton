# Exercício 14 – Unpacking com * e retorno

# def montar_confronto (time_a: str,
#                       time_b: str):
#     print(f"Confronto: {time_a} X {time_b}")


# times = ["Brasil", "Argentina"]
# confronto = montar_confronto(*times)
# print(confronto)

# Exercício 15 – Unpacking com * e valores padrão

# def calcular_media (nota1: float, nota2: float, nota3: float, bonus=0) -> float:
#     media = (nota1 + nota2 + nota3) / 3
#     media_bonus = media + bonus
#     return (media_bonus)

# notas1 = [8.5, 7.0, 9.5]

# resultado = calcular_media(*notas1)
# print(resultado)

# resultado_bonus= calcular_media(*notas1, bonus=1)
# print(resultado_bonus)

# notas2 = [8.5, 7.0, 9.5, 10.0]
# resultado2 = calcular_media(*notas2)
# print(resultado2)

# Observe o comportamento e explique por que o quarto valor deixa de representar uma nota e passa a ocupar o parâmetro bonus.
# Pq o quarto elemento da função é um parametro nomeado e já sai das 3 notas que foi passada com *.

# Exercício 16 – Unpacking com ** e argumentos nomeados

# def apresentar_jogador(nome: str, idade: int, posicao: str) -> None:
#     print(f"Jogador: {nome}\nIdade: {idade}\nPosição: {posicao}")

# dados_jogador = {"nome":"Zezin","idade":22,"posicao":"Meio-campo"}

# apresentar_jogador(**dados_jogador)

# Por que as chaves do dicionário precisam possuir os mesmos nomes dos parâmetros da função?
# Pq é o desempacotamento de argumentos nomeados. 

# Exercício 17 – *args recebendo e * desempacotando

# def calcular_total_gols (*gols: int) -> int:
#     return sum(gols)

# primeiro_tempo = [1, 2, 1]
# segundo_tempo = [2, 1]

# total = calcular_total_gols(*primeiro_tempo,*segundo_tempo)
# print(total)


# Depois, escreva comentários no código explicando a diferença entre:

# def calcular_total_gols(*gols):...

# e:

# calcular_total_gols(*primeiro_tempo)


# Explique qual * está recebendo vários argumentos e qual está desempacotando uma coleção.
# O * dentro da função calcular_total_gols está empacotando os argumentos e quando chamamos a função e colocamos o * ai desempacotamos.

# Exercício 18 – Parâmetros somente posicionais com /

# def registrar_placar(time_a: str,time_b: str,/,gols_a: int,gols_b: int) -> str:
#     print(f"Jogo: {time_a} X {time_b}\nPlacar: {gols_a} X {gols_b}")


# resultado = registrar_placar("Brasil","Argentina",gols_a=2,gols_b=1)
# print(resultado)


# Depois, tente:

# registrar_placar(time_a="Brasil",time_b="Argentina",gols_a=2,gols_b=1)


# Observe o erro e explique em um comentário qual é a função do / na assinatura.
# O / da função é dizer que tudo a esquerda dele tem que ser parametro posicional, não pode ser nomeado.

# Exercício 19 – Parâmetros somente nomeados com *

# def criar_jogador(nome: str,*,posicao: str,numero: int,titular: bool = False) -> str:
#     return f"Jogador: {nome}\n{posicao}\n{numero}\n{titular}"


# jogador = criar_jogador("Marta",posicao="Atacante",numero=10)
# print(jogador)


# Depois, faça outra chamada informando:

# jogador1 = criar_jogador("Marta",posicao="Atacante",numero=10,titular=True)
# print(jogador1)

# Por fim, tente executar:

# criar_jogador("Marta","Atacante",10)


# Observe o erro e explique em um comentário por que posicao e numero não podem ser passados por posição.
#  pq tudo depois do * tem que ser nominal.

# Exercício 20 – Desafio final: trabalhando com todos os tipos de argumentos

def registrar_jogo(mandante, visitante, /, competicao, *eventos,
                   estadio, encerrado=True, **informacoes):

    jogo = {
        "Mandante": mandante,
        "Visitante": visitante,
        "Competição": competicao,
        "Eventos": eventos,
        "Estádio": estadio,
        "Partida encerrada": encerrado,
        "Informações adicionais": informacoes
    }

    return jogo

partida = registrar_jogo(
    "Brasil",
    "Argentina",
    "Copa do Mundo",
    "Gol do Brasil",
    "Cartão amarelo",
    estadio="Maracanã",
    publico=70000,
    transmissao="TV")
        
print(partida)
print("=" * 40)

times = ["França", "Espanha"]

dados = {
    "estadio": "Stade de France",
    "publico": 65000,
    "transmissao": "Streaming"
}

partida2 = registrar_jogo(
    *times,
    "Eurocopa",
    "2 Gols da Espanha",
    "Cartão amarelo",
    "Substituição",
    **dados
)
print(partida2)

def exibir_partida(partida):
    print(f"Mandante: {partida['Mandante']}")
    print(f"Visitante: {partida['Visitante']}")
    print(f"Competição: {partida['Competição']}")

    print("\nEventos:")
    for evento in partida["Eventos"]:
        print(f"- {evento}")

    print("\nInformações adicionais:")
    for chave, valor in partida["Informações adicionais"].items():
        print(f"- {chave}: {valor}")

print("=" * 40)
exibir_partida(partida)
print("=" * 40)
exibir_partida(partida2)