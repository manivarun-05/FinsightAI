"""
Promoter Graph Module
Interactive promoter relationship network visualization
"""
import networkx as nx
import plotly.graph_objects as go
import pandas as pd
import os

def build_promoter_graph(company):
    """
    Build an interactive promoter relationship graph using Plotly
    """
    G = nx.Graph()

    # Enhanced example data (in real app, fetch from database/API)
    nodes = [
        {"id": company, "label": company, "color": "blue", "size": 20},
        {"id": "Promoter: Rajesh Sharma", "label": "Rajesh Sharma", "color": "orange", "size": 15},
        {"id": "Sister Company: Alpha Metals", "label": "Alpha Metals", "color": "green", "size": 12},
        {"id": "Past Default: Beta Industries", "label": "Beta Industries", "color": "red", "size": 10},
        {"id": "Director: Anita Sharma", "label": "Anita Sharma", "color": "purple", "size": 12},
        {"id": "Supplier: XYZ Corp", "label": "XYZ Corp", "color": "cyan", "size": 10},
        {"id": "Customer: Global Ltd", "label": "Global Ltd", "color": "yellow", "size": 10}
    ]

    edges = [
        (company, "Promoter: Rajesh Sharma", "Ownership"),
        ("Promoter: Rajesh Sharma", "Sister Company: Alpha Metals", "Related"),
        ("Promoter: Rajesh Sharma", "Past Default: Beta Industries", "Historical"),
        ("Promoter: Rajesh Sharma", "Director: Anita Sharma", "Family"),
        (company, "Supplier: XYZ Corp", "Business"),
        (company, "Customer: Global Ltd", "Business")
    ]

    # Add nodes
    for node in nodes:
        G.add_node(node["id"], **node)

    # Add edges
    for edge in edges:
        G.add_edge(edge[0], edge[1], relationship=edge[2])

    # Create Plotly figure
    pos = nx.spring_layout(G, seed=42)  # For consistent layout

    edge_x = []
    edge_y = []
    for edge in G.edges():
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]
        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])

    edge_trace = go.Scatter(
        x=edge_x, y=edge_y,
        line=dict(width=2, color='#888'),
        hoverinfo='none',
        mode='lines')

    node_x = []
    node_y = []
    node_text = []
    node_color = []
    node_size = []
    for node in G.nodes():
        x, y = pos[node]
        node_x.append(x)
        node_y.append(y)
        node_text.append(G.nodes[node]['label'])
        node_color.append(G.nodes[node]['color'])
        node_size.append(G.nodes[node]['size'] * 5)  # Scale size

    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode='markers+text',
        text=node_text,
        textposition="top center",
        hoverinfo='text',
        marker=dict(
            size=node_size,
            color=node_color,
            line_width=2))

    fig = go.Figure(data=[edge_trace, node_trace],
                    layout=go.Layout(
                        title=dict(
                            text=f"Promoter Network for {company}",
                            font=dict(size=16)
                        ),
                        showlegend=False,
                        hovermode='closest',
                        margin=dict(b=20,l=5,r=5,t=40),
                        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False))
                    )

    # Save as HTML
    os.makedirs("data", exist_ok=True)
    file_path = "data/promoter_graph.html"
    fig.write_html(file_path)
    return file_path
