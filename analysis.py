import matplotlib.pyplot as plt

def analyze_data(df, output_dir):
    numeric_df = df.select_dtypes(include='number')
    
    summary = numeric_df.describe()
    summary.to_csv(f"{output_dir}/summary_stats.csv")
    
    if numeric_df.shape[1] > 1:
        corr = numeric_df.corr()
        plt.figure(figsize=(10, 8))
        plt.imshow(corr, cmap='coolwarm')
        plt.colorbar()
        plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
        plt.yticks(range(len(corr.columns)), corr.columns)
        plt.savefig(f"{output_dir}/correlation_matrix.png")
        plt.close()
    
    print("Analysis complete: summary_stats.csv and correlation_matrix.png saved")