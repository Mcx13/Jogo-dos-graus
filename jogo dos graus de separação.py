# Base de filmes
filmes = {
    "X-Men: Primeira Classe": ["Jennifer Lawrence", "Kevin Bacon", "James McAvoy"],
    "Apollo 13": ["Kevin Bacon", "Tom Hanks", "Bill Paxton"],
    "Forrest Gump": ["Tom Hanks", "Robin Wright"],
    "The Hunger Games": ["Jennifer Lawrence", "Josh Hutcherson"],
    "Batman Forever": ["Val Kilmer", "Jim Carrey"],
    "The Mask": ["Jim Carrey", "Cameron Diaz"],
}

# Os atores que eu coloquei são esses 
# Jennifer Lawrence
# Kevin Bacon
# Tom Hanks
# Jim Carrey
# Cameron Diaz
# Val Kilmer

# O grafo de conexões entre os atores
grafo = {}
for filme, elenco in filmes.items():
    for ator in elenco:
        if ator not in grafo:
            grafo[ator] = []
        for colega in elenco:
            if colega != ator:
                grafo[ator].append((colega,filme))
    
# Função BFS

from collections import deque

def caminho_mais_curto(origem,destino):
    if origem not in grafo or destino not in grafo:
        return None
    
    fila = deque([(origem, [])])
    visitados = set()

    while fila:
        ator, caminho = fila.popleft()
        if ator == destino:
            return caminho
        if ator not in visitados:
            visitados.add(ator)
            for vizinho, filme in grafo[ator]:
                fila.append((vizinho, caminho+ [(ator, filme, vizinho)]))
    return None

# Exemplo de uso

pares = [
    ("Jennifer Lawrence", "Tom Hanks"),
    ("Jim Carrey", "Kevin Bacon"),
    ("Cameron Diaz", "Val Kilmer"),
    ("Jennifer Lawrence", "Cameron Diaz"),
    ("Tom Hanks", "Val Kilmer"),
    ("Kevin Bacon", "Jim Carrey"),
]

for origem, destino in pares:
    resultado = caminho_mais_curto(origem, destino)
    print(f"\nCaminho entre {origem} e {destino}:")
    if resultado:
        for passo in resultado:
            print(f"{passo[0]} atuou com {passo[2]} em '{passo[1]}'")
    else:
        print("Nenhuma conexão encontrada.")


            