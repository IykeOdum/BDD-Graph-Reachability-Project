import argparse
from bdd import RR, Even, Prime, RR2, RR2_star, check_edge, node_check, statement_A
from visualization import visualize_graph

def test_statements():
    """Runs all test cases and prints results."""
    print("\n--- Step 3.1: Base BDD Test Cases ---")
    print("RR(27,3):", check_edge(RR, 27, 3))       # True
    print("RR(16,20):", check_edge(RR, 16, 20))     # False
    print("EVEN(14):", node_check(Even, 14))         # True
    print("EVEN(13):", node_check(Even, 13))         # False
    print("PRIME(7):", node_check(Prime, 7))         # True
    print("PRIME(2):", node_check(Prime, 2))         # False

    print("\n--- Step 3.2: RR2 Test Cases ---")
    print("RR2(27,6):", check_edge(RR2, 27, 6))     # True
    print("RR2(27,9):", check_edge(RR2, 27, 9))     # False

    print("\n--- Step 3.4: StatementA ---")
    print("StatementA:", statement_A(Prime, Even, RR2_star))  # True

def main():
    parser = argparse.ArgumentParser(description="BDD Graph Reachability")
    
    parser.add_argument('--test', action='store_true',
                        help='Run all test cases')
    parser.add_argument('--visualize', action='store_true',
                        help='Visualize the graph')
    parser.add_argument('--reachable', nargs=2, type=int, metavar=('U', 'V'),
                        help='Check if node U can reach node V in a positive even number of steps')
    parser.add_argument('--edge', nargs=2, type=int, metavar=('I', 'J'),
                        help='Check if there is a direct edge from node I to node J')
    parser.add_argument('--node', nargs=2, type=str, metavar=('SET', 'I'),
                        help='Check if node I is in SET (even or prime)')

    args = parser.parse_args()

    # default behavior — run tests if no arguments given
    if not any(vars(args).values()):
        test_statements()
        return

    if args.test:
        test_statements()

    if args.visualize:
        visualize_graph()

    if args.reachable:
        u, v = args.reachable
        result = check_edge(RR2_star, u, v)
        print(f"Node {u} can reach node {v} in a positive even number of steps: {result}")

    if args.edge:
        i, j = args.edge
        result = check_edge(RR, i, j)
        print(f"Direct edge from {i} to {j}: {result}")

    if args.node:
        set_name, i = args.node[0].lower(), int(args.node[1])
        if set_name == 'even':
            print(f"Node {i} is even: {node_check(Even, i)}")
        elif set_name == 'prime':
            print(f"Node {i} is prime: {node_check(Prime, i)}")
        else:
            print(f"Unknown set '{set_name}'. Use 'even' or 'prime'.")

if __name__ == "__main__":
    main()