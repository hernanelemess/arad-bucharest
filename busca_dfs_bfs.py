from collections import deque

mapa = {
    'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    'Zerind': [('Arad', 75), ('Oradea', 71)],
    'Oradea': [('Zerind', 71), ('Sibiu', 151)],
    'Sibiu': [('Arad', 140), ('Oradea', 151), ('Fagaras', 99), ('Rimnicu Vilcea', 80)],
    'Timisoara': [('Arad', 118), ('Lugoj', 111)],
    'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
    'Mehadia': [('Lugoj', 70), ('Dobreta', 75)],
    'Dobreta': [('Mehadia', 75), ('Craiova', 120)],
    'Craiova': [('Dobreta', 120), ('Rimnicu Vilcea', 146), ('Pitesti', 138)],
    'Rimnicu Vilcea': [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],
    'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],
    'Pitesti': [('Rimnicu Vilcea', 97), ('Craiova', 138), ('Bucharest', 101)],
    'Bucharest': [('Fagaras', 211), ('Pitesti', 101), ('Giurgiu', 90), ('Urziceni', 85)],
    'Giurgiu': [('Bucharest', 90)],
    'Urziceni': [('Bucharest', 85), ('Hirsova', 98), ('Vaslui', 142)],
    'Hirsova': [('Urziceni', 98), ('Eforie', 86)],
    'Eforie': [('Hirsova', 86)],
    'Vaslui': [('Urziceni', 142), ('Iasi', 92)],
    'Iasi': [('Vaslui', 92), ('Neamt', 87)],
    'Neamt': [('Iasi', 87)],
}

# exercicio a

def busca_dfs(grafo, inicio, objetivo):

    pilha = [(inicio, [inicio], 0)]

    visitados = set()

    while pilha:
        no_atual, caminho, custo = pilha.pop()

        if no_atual == objetivo:
            return caminho, custo

        if no_atual not in visitados:
            visitados.add(no_atual)

            for vizinho, distancia in grafo[no_atual]:
                if vizinho not in visitados:
                    pilha.append((vizinho, caminho + [vizinho], custo + distancia))

    return None, 0  


# exercico b
def busca_bfs(grafo, inicio, objetivo):

    fila = deque([(inicio, [inicio], 0)])

    visitados = {inicio}

    while fila:
        no_atual, caminho, custo = fila.popleft()

        if no_atual == objetivo:
            return caminho, custo

        for vizinho, distancia in grafo[no_atual]:
            if vizinho not in visitados:
                visitados.add(vizinho)
                fila.append((vizinho, caminho + [vizinho], custo + distancia))

    return None, 0  

if __name__ == "__main__":
    origem = 'Arad'
    destino = 'Bucharest'

    caminho_dfs, custo_dfs = busca_dfs(mapa, origem, destino)
    print("--- DFS (Busca em Profundidade) ---")
    print(f"Caminho: {' -> '.join(caminho_dfs)}" if caminho_dfs else "Caminho não encontrado")
    print(f"Custo Total: {custo_dfs} km")

    print()

    caminho_bfs, custo_bfs = busca_bfs(mapa, origem, destino)
    print("--- BFS (Busca em Largura) ---")
    print(f"Caminho: {' -> '.join(caminho_bfs)}" if caminho_bfs else "Caminho não encontrado")
    print(f"Custo Total: {custo_bfs} km")
