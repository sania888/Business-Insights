import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)


# Setup output directory
OUTPUT_DIR = "public"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Function to evaluate shipping efficiency
def shipping_efficiency(df, save=False):
    
    # Ensure date columns are in datetime format
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors='coerce')
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors='coerce')

    # Calculate shipping duration
    df["Shipping Duration"] = (df["Ship Date"] - df["Order Date"]).dt.days

    
    # Average shipping duration per Ship Mode
    shipping_stats = df.groupby("Ship Mode")["Shipping Duration"].mean().sort_values()

    # Plot
    plt.figure(figsize=(8, 5))
    sns.barplot(x=shipping_stats.values, y=shipping_stats.index, palette="Set2", hue=shipping_stats.index, legend=False)
    plt.title("Average Shipping Duration by Shipping Mode")
    plt.xlabel("Average Shipping Duration (days)")
    plt.tight_layout()

    #Option to save vs show
    if save:
        from os import makedirs
        from os.path import join, exists
        output_dir = "public"
        if not exists(output_dir):
            makedirs(output_dir)
        graph_path = os.path.join(OUTPUT_DIR, "shipping_efficiency.png")
        plt.savefig(graph_path)
        plt.close()
    else:
        plt.show()
        graph_result = None

    insight_text = shipping_stats.round(2).to_string()
    return {
        "insight": f"🚚 Average Shipping Duration by Mode:\n\n{insight_text}",
        "graph": "shipping_efficiency.png"
    }

# Run independently for testing
if __name__ == "__main__":
    df = pd.read_csv("data/retail_data.csv", encoding="ISO-8859-1")
    result = shipping_efficiency(df, save=True)
    print(result["insight"])
    if result["graph"]:
        print("📊 Graph saved as:", result["graph"])