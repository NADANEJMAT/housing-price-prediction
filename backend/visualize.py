# Import required libraries
import matplotlib.pyplot as plt
import os

# Create prediction chart
def create_chart(predictions):

    # Get project paths
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    CHART_PATH = os.path.join(BASE_DIR, "frontend", "prediction_chart.png")

    # Create chart
    plt.figure(figsize=(10, 5))
    plt.plot(predictions[:50])
    plt.title("First 50 Housing Price Predictions")
    plt.xlabel("Sample Index")
    plt.ylabel("Predicted House Value")

    # Save chart
    plt.savefig(CHART_PATH)
    plt.close()

    return CHART_PATH