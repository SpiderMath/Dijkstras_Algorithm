import networkx as nx
from itertools import product
import csv
import os
import time

def fast_vv_calculate(n, m):
    """
    Calculates the exact vertex visibility number for a P_n x P_m grid
    by finding the maximum leaves in all valid shortest-path trees.
    """
    G = nx.grid_2d_graph(n, m)
    max_leaves_global = 0
    total_nodes = n * m

    for root in G.nodes():
        # 1. Compute exact shortest path distances from the root
        distances = nx.single_source_shortest_path_length(G, root)
        
        valid_parents = {}
        for node in G.nodes():
            if node == root:
                continue
            
            # 2. A valid parent MUST be exactly 1 step closer to the root
            valid_parents[node] = [
                neighbor for neighbor in G.neighbors(node) 
                if distances[neighbor] == distances[node] - 1
            ]
            
        nodes = list(valid_parents.keys())
        parent_options = [valid_parents[node] for node in nodes]
        
        # 3. Iterate through every valid Shortest Path Tree combination
        # The Cartesian product of all valid parents guarantees a valid tree
        for tree_edges in product(*parent_options):
            
            # Any node chosen as a parent is an "internal node"
            internal_nodes = set(tree_edges)
            internal_nodes.add(root) 
            
            # The leaves are whatever is left over
            leaves = total_nodes - len(internal_nodes)
            
            if leaves > max_leaves_global:
                max_leaves_global = leaves
                
    return max_leaves_global

def main():
    csv_filename = "fast_vv_data.csv"
    
    if not os.path.exists(csv_filename):
        with open(csv_filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["n", "m", "vv", "time_seconds"])

    # This will now run blazingly fast compared to the combination method.
    grids_to_test = [
        # (4, 5), (4, 6), (4, 7), (4, 8),
        # (5, 5), (5, 6), (5, 7)
        (4,9), (4,10), (5, 8)
    ]

    for n, m in grids_to_test:
        print(f"Calculating vv for P_{n} x P_{m}...")
        start_time = time.time()
        
        vv = fast_vv_calculate(n, m)
        
        elapsed = round(time.time() - start_time, 2)
        print(f"Result: vv(P_{n} x P_{m}) = {vv} (Took {elapsed}s)")
        
        with open(csv_filename, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([n, m, vv, elapsed])

if __name__ == "__main__":
    main()
