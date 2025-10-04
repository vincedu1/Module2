import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

# --- Load Hero-Hero network ---
hero_edges = pd.read_csv("hero-network.csv")

# Build undirected graph
g = nx.Graph()

# Add edges (heroes as nodes)
for _, row in hero_edges.iterrows():
    u, v = row[0], row[1]  # assuming columns are hero, hero
    if g.has_edge(u, v):
        g[u][v]['weight'] += 1
    else:
        g.add_edge(u, v, weight=1)

print("Nodes:", len(g.nodes))
print("Edges:", len(g.edges))

# Export to GraphML
nx.write_graphml(g, "marvel_hero_network.graphml")
print("GraphML exported to: marvel_hero_network.graphml")

# --- Centrality Measures ---
top_k = 10

# Degree Centrality
centrality_degree = nx.degree_centrality(g)
print("\nTop 10 by Degree Centrality")
for u in sorted(centrality_degree, key=centrality_degree.get, reverse=True)[:top_k]:
    print(u, centrality_degree[u])

# Betweenness Centrality (approximate for speed)
centrality_btw = nx.betweenness_centrality(g, k=100, normalized=True)
print("\nTop 10 by Betweenness Centrality")
for u in sorted(centrality_btw, key=centrality_btw.get, reverse=True)[:top_k]:
    print(u, centrality_btw[u])

# --- Visualization: Top 10 Degree & Betweenness ---
# Degree plot
deg_sorted = sorted(centrality_degree.items(), key=lambda x: x[1], reverse=True)[:top_k]
deg_names = [n for n, _ in deg_sorted]
deg_vals = [v for _, v in deg_sorted]

plt.figure(figsize=(10,6))
plt.barh(deg_names[::-1], deg_vals[::-1], color="steelblue")
plt.xlabel("Degree Centrality")
plt.title("Top 10 Marvel Characters by Degree Centrality")
plt.tight_layout()
plt.show()

# Betweenness plot
btw_sorted = sorted(centrality_btw.items(), key=lambda x: x[1], reverse=True)[:top_k]
btw_names = [n for n, _ in btw_sorted]
btw_vals = [v for _, v in btw_sorted]

plt.figure(figsize=(10,6))
plt.barh(btw_names[::-1], btw_vals[::-1], color="darkred")
plt.xlabel("Betweenness Centrality")
plt.title("Top 10 Marvel Characters by Betweenness Centrality")
plt.tight_layout()
plt.show()
