import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import os
import sys

def visualize_graph():
    """Visualizes the 32-node graph with nodes colored by type."""
    G = nx.DiGraph()

    # add all nodes and edges
    for i in range(32):
        G.add_node(i)
        j1 = (i + 3) % 32
        j2 = (i + 8) % 32
        G.add_edge(i, j1)
        G.add_edge(i, j2)

    # color nodes by type
    colors = []
    for i in range(32):
        if i in {3, 5, 7, 11, 13, 17, 19, 23, 29, 31}:
            colors.append('salmon')       # prime
        elif i % 2 == 0:
            colors.append('lightblue')    # even
        else:
            colors.append('lightgray')    # odd non-prime

    plt.figure(figsize=(14, 14))
    pos = nx.circular_layout(G)
    nx.draw(G, pos,
            node_color=colors,
            with_labels=True,
            node_size=800,
            font_size=9,
            arrows=True,
            arrowsize=10,
            edge_color='gray')

    # legend
    legend = [
        Patch(color='salmon', label='prime'),
        Patch(color='lightblue', label='even'),
        Patch(color='lightgray', label='odd non-prime')
    ]
    plt.legend(handles=legend, loc='upper right', fontsize=12)
    plt.title("32-Node Graph (edges: +3 and +8 mod 32)", fontsize=14)
    plt.savefig("graph.png", dpi=150, bbox_inches='tight')
    
    # try to display inline, fall back to opening with OS
    if os.environ.get('TERM_PROGRAM') == 'iTerm.app':
        # iTerm2 on Mac supports inline images
        os.system("imgcat graph.png")
    elif sys.platform == 'win32':
        os.startfile("graph.png")
    elif 'microsoft' in open('/proc/version').read().lower():
        # WSL — open with Windows explorer
        os.system("explorer.exe graph.png")
    elif sys.platform == 'darwin':
        os.system("open graph.png")
    else:
        # Linux with display server
        try:
            import matplotlib
            matplotlib.use('TkAgg')
            plt.show()
        except:
            print("Graph saved to graph.png")