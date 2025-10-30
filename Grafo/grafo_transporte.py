import networkx as nx
import matplotlib.pyplot as plt

def load_graph(filename):
    G = nx.Graph() 
    with open(filename, 'r') as f:
        for line in f:
            data = line.strip().split()
            if len(data) == 3:
                source, target, distance = data
                G.add_edge(source, target, weight=float(distance))
    return G

def draw_graph(G):
    pos = nx.spring_layout(G, seed=42)
    weights = nx.get_edge_attributes(G, 'weight')

    plt.figure(figsize=(10, 6))
    nx.draw_networkx_nodes(G, pos, node_size=600, node_color='skyblue')
    nx.draw_networkx_edges(G, pos, width=1.5)
    nx.draw_networkx_labels(G, pos, font_size=10, font_color='black')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=weights, font_size=8)

    plt.title("Mapa de estaciones - Grafo de transporte", fontsize=14)
    plt.axis('off')
    plt.show()

if __name__ == "__main__":
    G = load_graph("estaciones.txt")
    draw_graph(G)
