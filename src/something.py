import multiprocessing as mp
import time
import json
import os

# ==========================================
# 0. TERMINAL COLORS
# ==========================================
class Color:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

# ==========================================
# 1. BASE CONSTANTS
# ==========================================
def calc_base_constants(delta):
    r"""Calculates S and T as defined in the paper."""
    S = delta * (delta + 1) // 2
    T = delta * (delta + 1) * (delta + 2) // 6
    return S, T

# ==========================================
# 2. TRANSMISSION FORMULAS (O(1) Time)
# ==========================================
def calc_tr_center(delta, q, T):
    r"""Transmission of the center node c."""
    return T - delta + (q + 1)

def calc_tr_unmodified_path_node(k, j, delta, q, S, T):
    r"""Transmission of v_{k,j} where k < \Delta."""
    tr_orig = T + j * (S - 2 * k + j)
    return tr_orig - delta + (q + 1)

def calc_tr_modified_path_node(j, delta, q, S, T):
    r"""Transmission of v_{\Delta,j} where j < \Delta."""
    tr_orig = T + j * (S - 2 * delta + j)
    return tr_orig - (delta - j) + (abs(j - q) + 1)

def calc_tr_moved_leaf(delta, q):
    r"""Transmission of r (the moved leaf). Runs in O(\Delta)."""
    tr_r = q + 1 
    
    for k in range(1, delta):
        tr_r += k * (q + 1) + (k * (k + 1) // 2)
        
    for j in range(1, delta):
        tr_r += 1 + abs(j - q)
        
    return tr_r

# ==========================================
# 3. CORE LOGIC
# ==========================================
def get_all_transmissions(delta, q):
    """Generates all transmission scores using pure algebra."""
    S, T = calc_base_constants(delta)
    transmissions = []
    
    transmissions.append(calc_tr_center(delta, q, T))
    transmissions.append(calc_tr_moved_leaf(delta, q))
    
    for k in range(1, delta):
        for j in range(1, k + 1):
            transmissions.append(calc_tr_unmodified_path_node(k, j, delta, q, S, T))
            
    for j in range(1, delta):
        transmissions.append(calc_tr_modified_path_node(j, delta, q, S, T))
        
    return transmissions

def is_ti_algebraic(delta, q):
    """Checks for collisions using a hash set."""
    transmissions = get_all_transmissions(delta, q)
    return len(set(transmissions)) == len(transmissions)

def check_q(args):
    """Helper function to unpack arguments for multiprocessing"""
    delta, q = args
    if is_ti_algebraic(delta, q):
        return q
    return None
# ==========================================
# 4. PARALLEL EXECUTION & JSON SAVING (UPGRADED)
# ==========================================
def find_patterns_parallel(start_s, end_s, filename="ti_results.json"):
    print(f"{Color.HEADER}{Color.BOLD}{'s':<4} | {'Delta':<6} | Valid 'q' values{Color.RESET}")
    print(f"{Color.BLUE}" + "-" * 60 + f"{Color.RESET}")

    start_time = time.time()
    
    # Load existing JSON to avoid overwriting previous data
    results_dict = {}
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as f:
                results_dict = json.load(f)
            print(f"{Color.CYAN}[*] Loaded existing data from {filename}{Color.RESET}")
        except json.JSONDecodeError:
            print(f"{Color.WARNING}[!] JSON file corrupted or empty. Creating new data.{Color.RESET}")

    # Set up parallel processing
    num_cores = max(1, mp.cpu_count() - 1) 
    pool = mp.Pool(processes=num_cores)
    
    try:
        for s in range(start_s, end_s + 1):
            delta = s**2 + 1
            tasks = [(delta, q) for q in range(1, delta)]
            
            # Run the heavy math in parallel
            results = pool.map(check_q, tasks)
            valid_qs = [q for q in results if q is not None]
            
            # Update the dictionary
            results_dict[str(s)] = valid_qs
            
            # ---> THE FIX: WRITE TO JSON IMMEDIATELY <---
            with open(filename, 'w') as f:
                json.dump(results_dict, f, indent=4)
            
            # Format terminal output
            if not valid_qs:
                print(f"{Color.WARNING}{s:<4}{Color.RESET} | {Color.CYAN}{delta:<6}{Color.RESET} | {Color.FAIL}NONE (Saved to JSON){Color.RESET}")
            else:
                q_str = ", ".join(map(str, valid_qs))
                display_str = q_str[:37] + "..." if len(q_str) > 40 else q_str
                print(f"{Color.WARNING}{s:<4}{Color.RESET} | {Color.CYAN}{delta:<6}{Color.RESET} | {Color.GREEN}{display_str} (Saved to JSON){Color.RESET}")
                
    except KeyboardInterrupt:
        print(f"\n{Color.FAIL}[!] Process interrupted! Your progress up to the last completed 's' is already saved in {filename}.{Color.RESET}")
        
    finally:
        pool.close()
        pool.join()
        
        print(f"{Color.BLUE}" + "-" * 60 + f"{Color.RESET}")
        print(f"{Color.BOLD}Parallel execution finished in {time.time() - start_time:.4f} seconds.{Color.RESET}")

if __name__ == "__main__":
    # You can now specify any custom start and stop values!
    # e.g., starting at 50 and stopping at 75
    find_patterns_parallel(start_s=119, end_s=120)
