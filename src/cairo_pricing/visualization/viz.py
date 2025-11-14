import matplotlib.pyplot as plt
import seaborn as sns

def plot_price_distribution(df):
    plt.figure(figsize=(10, 6))
    sns.histplot(df['price_egp'], bins=50, kde=True)
    plt.title('Price Distribution of Apartments')
    plt.xlabel('Price (EGP)')
    plt.ylabel('Frequency')
    plt.grid()
    plt.show()

def plot_actual_vs_predicted(y_true, y_pred):
    plt.figure(figsize=(10, 6))
    plt.scatter(y_true, y_pred, alpha=0.5)
    plt.plot([y_true.min(), y_true.max()], [y_true.min(), y_true.max()], 'r--')
    plt.title('Actual vs Predicted Prices')
    plt.xlabel('Actual Price (EGP)')
    plt.ylabel('Predicted Price (EGP)')
    plt.grid()
    plt.show()

def plot_residuals(y_true, y_pred):
    residuals = y_true - y_pred
    plt.figure(figsize=(10, 6))
    sns.histplot(residuals, bins=50, kde=True)
    plt.title('Residuals Distribution')
    plt.xlabel('Residuals (EGP)')
    plt.ylabel('Frequency')
    plt.grid()
    plt.show()