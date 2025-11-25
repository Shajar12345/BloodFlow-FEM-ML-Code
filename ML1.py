import matplotlib.pyplot as plt

# Data dictionary
quantities = {
    "Velocity (m/s)": {
        "Normal Blood": 0.315,
        "Tumor (No Nanoparticles)": 0.3536,
        "Tumor (With Nanoparticles)": 0.3213
    },
    "Pressure (Pa)": {
        "Normal Blood": 314,
        "Tumor (No Nanoparticles)": 157,
        "Tumor (With Nanoparticles)": 328
    },
    "WSS (Pa)": {
        "Normal Blood": 9.5,
        "Tumor (No Nanoparticles)": 13.9582,
        "Tumor (With Nanoparticles)": 11.1980
    }
}

# Color map
colors = {
    "Normal Blood": "green",
    "Tumor (No Nanoparticles)": "red",
    "Tumor (With Nanoparticles)": "blue"
}

# Generate and save bar plots
for quantity, values in quantities.items():
    fig, ax = plt.subplots(figsize=(8, 5))
    
    labels = list(values.keys())
    data = list(values.values())
    bar_colors = [colors[label] for label in labels]
    
    bars = ax.bar(labels, data, color=bar_colors)

    # Set plot titles and grid
    ax.set_ylabel(quantity)
    ax.set_title(f"{quantity} Comparison")
    ax.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()

    # Get axis limit and calculate offset for labels
    ymax = ax.get_ylim()[1]
    offset = 0.002 * ymax  # 2% of axis height for spacing

    # Add value labels above bars
    for bar in bars:
        height = bar.get_height()
        label = f"{height:.1f}" if height > 10 else f"{height:.3f}"
        ax.text(bar.get_x() + bar.get_width() / 2,
                height + offset,
                label,
                ha='center', va='bottom', fontsize=9)

    # Fix filename for saving
    safe_title = (
        quantity.lower()
        .replace(" ", "_")
        .replace("(", "")
        .replace(")", "")
        .replace("/", "_per_")
    )
    
    plt.savefig(f"{safe_title}_comparison.png", dpi=300)
    plt.show()
