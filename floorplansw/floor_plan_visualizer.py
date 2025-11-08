import yaml
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def load_floor_plan(yaml_file):
    with open(yaml_file, 'r') as file:
        return yaml.safe_load(file)

def draw_floor_plan(floor_plan):
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(12, 10))
    
    # Get dimensions
    plot = floor_plan['plot_dimensions']
    walls = floor_plan['compound_wall']['thickness']
    offsets = floor_plan['offsets']
    gates = floor_plan['gates']['width']
    
    # Plot dimensions
    width = plot['east_side']  # width is east-west
    height = plot['north_side']  # height is north-south
    
    # Draw outer boundary (plot limits)
    outer_boundary = patches.Rectangle(
        (0, 0), width, height,
        linewidth=1,
        edgecolor='black',
        facecolor='none',
        label='Plot Boundary'
    )
    ax.add_patch(outer_boundary)
    
    # Draw west side gate at plot boundary
    if gates['west_middle'] > 0:
        gate_width = gates['west_middle']
        gate_y = height/2 - gate_width/2  # Center the gate
        
        # Create a gap in the boundary for the gate
        gate = patches.Rectangle(
            (0, gate_y),
            0.2,  # Small depth for visual representation
            gate_width,
            linewidth=1,
            edgecolor='black',
            facecolor='white',
            label='Gate'
        )
        ax.add_patch(gate)
        
        # Add gate symbol (double line)
        plt.plot([0, 0.2], [gate_y, gate_y], 'k-', linewidth=2)
        plt.plot([0, 0.2], [gate_y + gate_width, gate_y + gate_width], 'k-', linewidth=2)
    
    # Draw offset boundaries with distinct lines for each side
    # West setback line (5 feet)
    plt.plot([offsets['west_side'], offsets['west_side']], 
             [offsets['south_side'], height - offsets['north_side']], 
             'r--', linewidth=1, label='Setback Line')
    
    # East setback line (3 feet)
    plt.plot([width - offsets['east_side'], width - offsets['east_side']], 
             [offsets['south_side'], height - offsets['north_side']], 
             'r--', linewidth=1)
    
    # North setback line (3 feet)
    plt.plot([offsets['west_side'], width - offsets['east_side']], 
             [height - offsets['north_side'], height - offsets['north_side']], 
             'r--', linewidth=1)
    
    # South setback line (3 feet)
    plt.plot([offsets['west_side'], width - offsets['east_side']], 
             [offsets['south_side'], offsets['south_side']], 
             'r--', linewidth=1)
    
    # Draw compound walls with offset from plot boundary
    wall_offset = floor_plan['compound_wall']['offset_from_plot']
    
    # North wall
    north_wall = patches.Rectangle(
        (wall_offset['west_side'], height - wall_offset['north_side'] - walls['north_side']),
        width - wall_offset['west_side'] - wall_offset['east_side'],
        walls['north_side'],
        linewidth=1,
        edgecolor='black',
        facecolor='gray',
        label='Compound Wall'
    )
    ax.add_patch(north_wall)

    # South wall
    south_wall = patches.Rectangle(
        (wall_offset['west_side'], wall_offset['south_side']),
        width - wall_offset['west_side'] - wall_offset['east_side'],
        walls['south_side'],
        linewidth=1,
        edgecolor='black',
        facecolor='gray'
    )
    ax.add_patch(south_wall)

    # West wall (with gate gap if present)
    if gates['west_middle'] > 0:
        gate_y = height/2 - gates['west_middle']/2
        # Lower part of west wall
        west_wall_lower = patches.Rectangle(
            (wall_offset['west_side'], wall_offset['south_side']),
            walls['west_side'],
            gate_y - wall_offset['south_side'],
            linewidth=1,
            edgecolor='black',
            facecolor='gray'
        )
        ax.add_patch(west_wall_lower)
        # Upper part of west wall
        west_wall_upper = patches.Rectangle(
            (wall_offset['west_side'], gate_y + gates['west_middle']),
            walls['west_side'],
            height - wall_offset['north_side'] - (gate_y + gates['west_middle']),
            linewidth=1,
            edgecolor='black',
            facecolor='gray'
        )
        ax.add_patch(west_wall_upper)
    else:
        west_wall = patches.Rectangle(
            (wall_offset['west_side'], wall_offset['south_side']),
            walls['west_side'],
            height - wall_offset['south_side'] - wall_offset['north_side'],
            linewidth=1,
            edgecolor='black',
            facecolor='gray'
        )
        ax.add_patch(west_wall)

    # East wall
    east_wall = patches.Rectangle(
        (width - wall_offset['east_side'] - walls['east_side'], wall_offset['south_side']),
        walls['east_side'],
        height - wall_offset['south_side'] - wall_offset['north_side'],
        linewidth=1,
        edgecolor='black',
        facecolor='gray'
    )
    ax.add_patch(east_wall)
    
    # Add offset measurements
    offset_style = {'ha': 'center', 'va': 'center', 'size': 8}
    plt.text(width/2, wall_offset['north_side']/2, f"{wall_offset['north_side']:.2f}m", **offset_style)
    plt.text(width/2, height - wall_offset['north_side']/2, f"{wall_offset['north_side']:.2f}m", **offset_style)
    plt.text(wall_offset['west_side']/2, height/2, f"{wall_offset['west_side']:.2f}m", **offset_style, rotation=90)
    plt.text(width - wall_offset['east_side']/2, height/2, f"{wall_offset['east_side']:.2f}m", **offset_style, rotation=90)
    
    # Set axis properties
    ax.set_xlim(-2, width + 2)  # Extended for direction indicators
    ax.set_ylim(-1.5, height + 1.5)  # Extended for direction indicators
    ax.set_aspect('equal')
    
    # Hide axes
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    
    # Add title
    plt.title('Floor Plan Diagram')
    
    # Add legend outside the plot area to the right
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    
    # Add direction indicators
    plt.text(width/2, height + 0.8, 'N', ha='center', va='center', fontsize=12, fontweight='bold')
    plt.text(width/2, -0.8, 'S', ha='center', va='center', fontsize=12, fontweight='bold')
    plt.text(-0.8, height/2, 'W', ha='center', va='center', fontsize=12, fontweight='bold')
    plt.text(width + 0.8, height/2, 'E', ha='center', va='center', fontsize=12, fontweight='bold')
    
    # Add plot dimensions labels
    plt.text(width/2, -0.5, f'Plot Width: {width}m', ha='center', fontsize=8)
    plt.text(-0.5, height/2, f'Plot Height: {height}m', va='center', rotation=90, fontsize=8)
    
    # Add compound wall thickness labels
    plt.text(width/2, height + 0.2, f'North Wall: {walls["north_side"]:.3f}m', ha='center', fontsize=8)
    plt.text(width/2, -0.2, f'South Wall: {walls["south_side"]:.3f}m', ha='center', fontsize=8)
    plt.text(-0.2, height/2, f'West Wall: {walls["west_side"]:.3f}m', va='center', rotation=90, fontsize=8)
    plt.text(width + 0.2, height/2, f'East Wall: {walls["east_side"]:.3f}m', va='center', rotation=90, fontsize=8)
    
    # Add setback labels
    plt.text(width/2, height - offsets['north_side']/2, f'Setback: {offsets["north_side"]:.3f}m', ha='center', fontsize=8)
    plt.text(width/2, offsets['south_side']/2, f'Setback: {offsets["south_side"]:.3f}m', ha='center', fontsize=8)
    plt.text(offsets['west_side']/2, height/2, f'Setback: {offsets["west_side"]:.3f}m', va='center', rotation=90, fontsize=8)
    plt.text(width - offsets['east_side']/2, height/2, f'Setback: {offsets["east_side"]:.3f}m', va='center', rotation=90, fontsize=8)
    
    # Add gate label if present
    if gates['west_middle'] > 0:
        gate_y = height/2 - gates['west_middle']/2
        plt.text(-1.0, height/2, f'Gate: {gates["west_middle"]}m', va='center', rotation=90, fontsize=8)
    
    # Adjust layout to prevent legend cutoff
    plt.tight_layout()
    # Add extra space on the right for the legend
    plt.subplots_adjust(right=0.85)
    
    # Show grid
    plt.grid(True, linestyle=':')
    
    return fig

def main():
    # Load the floor plan
    yaml_file = '/Users/kishore/myprojects/ConstructionSW/floorplansw/floor_plan_spec.yaml'
    floor_plan = load_floor_plan(yaml_file)
    
    # Draw the floor plan
    fig = draw_floor_plan(floor_plan)
    
    # Save the diagram
    plt.savefig('floor_plan_diagram.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("Floor plan diagram has been generated as 'floor_plan_diagram.png'")

if __name__ == "__main__":
    main()
