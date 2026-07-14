def profile_data(df):
    report = {}
    report['shape'] = df.shape
    report['missing_pct'] = (df.isnull().mean() * 100).to_dict()
    report['duplicates'] = df.duplicated().sum()
    report['cardinality'] = {col: df[col].nunique() for col in df.columns}
    
    print("\n--- DATA PROFILE ---")
    print(f"Shape: {report['shape']}")
    print(f"Duplicates: {report['duplicates']}")
    for col, pct in report['missing_pct'].items():
        if pct > 0:
            print(f"  {col}: {pct:.1f}% missing")
    
    return report