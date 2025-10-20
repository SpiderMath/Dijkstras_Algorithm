from typing import Literal
from .utils import create_arbitrary_graphs, compare_dijkstra_results, normalise_dijkstra_preds
from algorithms import dijkstra_adj_list_fib_heap
import timeit
import matplotlib.pyplot as plt
import networkx as nx
import json
from pyvis.network import Network

basepath = "output/real_world/dijkstra_adj_list_fib_heap"
djk = dijkstra_adj_list_fib_heap.dijkstra_fibonacci_heap

def custom():
    json_file_path = "data/example/figure_1.json"
    G = nx.Graph()

    try:
        with open(json_file_path, 'r') as f:
            data = json.load(f)
            G = nx.node_link_graph(data, edges="edges")

        print(f"Successfully loaded graph from {json_file_path}.")
        print(f"Graph has {G.number_of_nodes()} nodes and {G.number_of_edges()} edges.")

    except FileNotFoundError:
        print(f"--- WARNING: File not found at {json_file_path} ---")

    except Exception as e:
        print(f"Error loading graph from JSON: {e}")
        print("The file might not be in 'node-link' format. Please check the file.")
        exit()

    if G.number_of_nodes() == 0:
        print("Graph is empty. Exiting.")
        exit()

    source_node = list(G.nodes())[0]
    print(f"Running Dijkstra's algorithm from source node: {source_node}")

    distances, predecessors = djk(G, source_node)

    # The predecessors dict defines the shortest-path tree
    tree_edges = set()
    for node, pred in predecessors.items():
        if pred is not None:
            # We add a sorted tuple to uniquely identify undirected edges
            tree_edges.add(tuple(sorted((node, pred))))

    print(f"Identified {len(tree_edges)} edges in the shortest-path tree.")

    try:
        pos = nx.spring_layout(G, k=0.1, iterations=20)
    except Exception as e:
        pos = nx.spring_layout(G)

    edge_colors = []
    edge_widths = []

    for u, v in G.edges():
        if tuple(sorted((u, v))) in tree_edges:
            edge_colors.append('red')
            edge_widths.append(1.5) # Thinner for a static plot
        else:
            edge_colors.append('#cccccc') # Gray
            edge_widths.append(0.25)   # Much thinner for a static plot

    print("Drawing graph with Matplotlib... (this may take a moment)")
    plt.figure(figsize=(20, 20))

    nx.draw_networkx_nodes(G, pos, node_size=10, node_color='blue')
    nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=edge_widths)

    plt.axis('off') # Hide the axes

    output_path = 'output/sample/fig_1_bin_heap.png'

    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.clf()

    json_file_path = f"data/example/figure_2.json"
    G = nx.Graph()

    try:
        with open(json_file_path, 'r') as f:
            data = json.load(f)
            G = nx.node_link_graph(data, edges="edges")

        print(f"Successfully loaded graph from {json_file_path}.")
        print(f"Graph has {G.number_of_nodes()} nodes and {G.number_of_edges()} edges.")

    except FileNotFoundError:
        print(f"--- WARNING: File not found at {json_file_path} ---")

    except Exception as e:
        print(f"Error loading graph from JSON: {e}")
        print("The file might not be in 'node-link' format. Please check the file.")
        exit()

    if G.number_of_nodes() == 0:
        print("Graph is empty. Exiting.")
        exit()

    source_node = list(G.nodes())[0]
    print(f"Running Dijkstra's algorithm from source node: {source_node}")

    distances, predecessors = djk(G, source_node)

    # The predecessors dict defines the shortest-path tree
    tree_edges = set()
    for node, pred in predecessors.items():
        if pred is not None:
            # We add a sorted tuple to uniquely identify undirected edges
            tree_edges.add(tuple(sorted((node, pred))))

    print(f"Identified {len(tree_edges)} edges in the shortest-path tree.")

    try:
        pos = nx.spring_layout(G, k=0.1, iterations=20)
    except Exception as e:
        pos = nx.spring_layout(G)

    edge_colors = []
    edge_widths = []

    for u, v in G.edges():
        if tuple(sorted((u, v))) in tree_edges:
            edge_colors.append('red')
            edge_widths.append(1.5) # Thinner for a static plot
        else:
            edge_colors.append('#cccccc') # Gray
            edge_widths.append(0.25)   # Much thinner for a static plot

    print("Drawing graph with Matplotlib... (this may take a moment)")
    plt.figure(figsize=(20, 20))

    nx.draw_networkx_nodes(G, pos, node_size=10, node_color='blue')
    nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=edge_widths)

    plt.axis('off') # Hide the axes

    output_path = 'output/sample/fig_2_bin_heap.png'

    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.clf()


def real_world():
    # Dhaka Road Data
    txt_file_path = "data/real_world/dhaka_road_data.txt"
    G = nx.Graph()

    try:
        G = nx.read_weighted_edgelist(txt_file_path, create_using=nx.Graph)
        print(f"Successfully loaded graph from {txt_file_path}.")
        print(f"Graph has {G.number_of_nodes()} nodes and {G.number_of_edges()} edges.")

    except FileNotFoundError:
        print(f"--- WARNING: File not found at {txt_file_path} ---")

    except Exception as e:
        print(f"Error loading graph from TXT: {e}")
        print("The file might not be in 'weighted edge list' format. Please check the file.")
        exit()

    if G.number_of_nodes() == 0:
        print("Graph is empty. Exiting.")
        exit()

    source_node = list(G.nodes())[0]
    print(f"Running Dijkstra's algorithm from source node: {source_node}")

    distances, predecessors = djk(G, source_node)

    # The predecessors dict defines the shortest-path tree
    tree_edges = set()
    for node, pred in predecessors.items():
        if pred is not None:
            # We add a sorted tuple to uniquely identify undirected edges
            tree_edges.add(tuple(sorted((node, pred))))

    print(f"Identified {len(tree_edges)} edges in the shortest-path tree.")

    nt = Network(height="800px", width="100%", notebook=True, directed=False)

    # Add all nodes from the graph
    nt.add_nodes(list(G.nodes()))

    # Add all edges, coloring them based on tree membership
    for u, v in G.edges():
        # Check if this edge is part of our shortest-path tree
        edge_tuple = tuple(sorted((u, v)))
        
        if edge_tuple in tree_edges:
            # Tree edges are RED and thicker
            nt.add_edge(u, v, color='red', width=4.5)
        else:
            # Other edges are GRAY and thinner
            nt.add_edge(u, v, color='#cccccc', width=0.5)

    output_file = f'{basepath}/dhaka_tree.html'
    nt.save_graph(output_file)


    # EPA Web
    json_file_path = f"data/real_world/web_EPA.json"
    G = nx.Graph()

    try:
        with open(json_file_path, 'r') as f:
            data = json.load(f)
            G = nx.node_link_graph(data, edges="edges")
            
        print(f"Successfully loaded graph from {json_file_path}.")
        print(f"Graph has {G.number_of_nodes()} nodes and {G.number_of_edges()} edges.")

    except FileNotFoundError:
        print(f"--- WARNING: File not found at {json_file_path} ---")

    except Exception as e:
        print(f"Error loading graph from JSON: {e}")
        print("The file might not be in 'node-link' format. Please check the file.")
        exit()

    if G.number_of_nodes() == 0:
        print("Graph is empty. Exiting.")
        exit()

    source_node = list(G.nodes())[0]
    print(f"Running Dijkstra's algorithm from source node: {source_node}")

    distances, predecessors = djk(G, source_node)

    # The predecessors dict defines the shortest-path tree
    tree_edges = set()
    for node, pred in predecessors.items():
        if pred is not None:
            # We add a sorted tuple to uniquely identify undirected edges
            tree_edges.add(tuple(sorted((node, pred))))

    print(f"Identified {len(tree_edges)} edges in the shortest-path tree.")

    nt = Network(height="800px", width="100%", notebook=True, directed=False)

    # Add all nodes from the graph
    nt.add_nodes(list(G.nodes()))

    # Add all edges, coloring them based on tree membership
    for u, v in G.edges():
        # Check if this edge is part of our shortest-path tree
        edge_tuple = tuple(sorted((u, v)))
        
        if edge_tuple in tree_edges:
            # Tree edges are RED and thicker
            nt.add_edge(u, v, color='red', width=4.5)
        else:
            # Other edges are GRAY and thinner
            nt.add_edge(u, v, color='#cccccc', width=0.5)

    output_file = f'{basepath}/epa_web_tree.html'
    nt.save_graph(output_file)

    # LASTFM Asia
    json_file_path = 'data/real_world/lastfm_asia_edges.json'
    G = nx.Graph()

    try:
        with open(json_file_path, 'r') as f:
            data = json.load(f)
            G = nx.node_link_graph(data, edges="edges")
            
        print(f"Successfully loaded graph from {json_file_path}.")
        print(f"Graph has {G.number_of_nodes()} nodes and {G.number_of_edges()} edges.")

    except FileNotFoundError:
        print(f"--- WARNING: File not found at {json_file_path} ---")

    except Exception as e:
        print(f"Error loading graph from JSON: {e}")
        print("The file might not be in 'node-link' format. Please check the file.")
        exit()

    if G.number_of_nodes() == 0:
        print("Graph is empty. Exiting.")
        exit()

    source_node = list(G.nodes())[0]
    print(f"Running Dijkstra's algorithm from source node: {source_node}")

    distances, predecessors = djk(G, source_node)

    # The predecessors dict defines the shortest-path tree
    tree_edges = set()
    for node, pred in predecessors.items():
        if pred is not None:
            # We add a sorted tuple to uniquely identify undirected edges
            tree_edges.add(tuple(sorted((node, pred))))

    print(f"Identified {len(tree_edges)} edges in the shortest-path tree.")

    nt = Network(height="800px", width="100%", notebook=True, directed=False)

    # Add all nodes from the graph
    nt.add_nodes(list(G.nodes()))

    # Add all edges, coloring them based on tree membership
    for u, v in G.edges():
        # Check if this edge is part of our shortest-path tree
        edge_tuple = tuple(sorted((u, v)))
        
        if edge_tuple in tree_edges:
            # Tree edges are RED and thicker
            nt.add_edge(u, v, color='red', width=4.5)
        else:
            # Other edges are GRAY and thinner
            nt.add_edge(u, v, color='#cccccc', width=0.5)

    output_file = f'{basepath}/lastfm_tree.html'
    nt.save_graph(output_file)

def benchmark():
    # Varying density, constant n
    n = 1000
    SOURCE = 0
    print("Checking for constant n")

    results = []
    for p in [i / 10.0 for i in range(1, 10)]:
        print(f"Checking for p = {p}")
        graph = create_arbitrary_graphs(n, p)

        benchmark_fn = lambda: dijkstra_adj_list_bin_heap.dijkstra_binary_heap(graph, SOURCE)
        number_of_runs = 10

        total_time = timeit.timeit(benchmark_fn, number=number_of_runs)
        avg_time = total_time / number_of_runs

        results.append({
            "p": p, "avg_time": avg_time,
        })

    path = f"{basepath}/time_vs_prob_with_{n}.png"
    plt.plot([item["p"] for item in results], [item["avg_time"] for item in results])
    plt.xlabel("Edge Probability")
    plt.ylabel("Average Time (seconds)")
    plt.title(f"Runtime vs. Number of Nodes (number of nodes: {n})")
    plt.tight_layout()
    plt.savefig(path)
    
    plt.clf()


    # Varying n, 'constant' densities
    final_results = []

    for p in [i / 10.0 for i in range(1, 10)]:
        results = []
        for n_exp in range(1, 5):
            n = 10**n_exp

            print(f"Checking at probability {p}, vertex count {n}")
            graph = create_arbitrary_graphs(n, p)

            # if compare_dijkstra_results(graph, SOURCE, dijkstra_adj_list_bin_heap.dijkstra_binary_heap):
            #     raise Exception("Dijkstra Binary Heap implementation went wrong v/s NetworkX implementation")

            benchmark_fn = lambda: dijkstra_adj_list_bin_heap.dijkstra_binary_heap(graph, SOURCE)
            number_of_runs = 10

            total_time = timeit.timeit(benchmark_fn, number=number_of_runs)
            avg_time = total_time / number_of_runs

            results.append({
                "n": n, "avg_time": avg_time,
            })

        final_results.append({
            "p": p,
            "res": results,
        })

    for i in final_results:
        path = f"{basepath}/time_vs_n_with_prob_{i["p"]}.png"
        plt.plot([item["n"] for item in i["res"]], [item["avg_time"] for item in i["res"]])
        plt.xlabel("n (Number of Nodes)")
        plt.ylabel("Average Time (seconds)")
        plt.xscale('log')
        plt.title(f"Runtime vs. Number of Nodes (edge probability {i['p']})")
        plt.tight_layout()
        plt.savefig(path)
        plt.clf()

    print("Saved your files at {basepath}")


def test(dataset: Literal["CUSTOM", "REAL_WORLD", "BENCHMARK"]):
    if dataset == "CUSTOM":
        return custom
    elif dataset == "REAL_WORLD":
        return real_world
    else:
        return benchmark
