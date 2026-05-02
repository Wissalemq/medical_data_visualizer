from medical_data_visualizer import draw_cat_plot, draw_heat_map

# Run both functions
if __name__ == "__main__":
    print("Generating categorical plot...")
    draw_cat_plot()

    print("Generating heatmap...")
    draw_heat_map()

    print("Done! Check your folder for catplot.png and heatmap.png")