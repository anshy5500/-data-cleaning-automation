import pandas as pd
import json

def load_config(config_path="config.json"):
    with open(config_path, 'r') as f:
        return json.load(f)

def flag_issues(df, config):
    flagged_rows = []
    std_threshold = config.get("outlier_std_threshold", 3)
    
    for idx, row in df.iterrows():
        for col in df.columns:
            value = row[col]
            
            if pd.isnull(value):
                flagged_rows.append({
                    'row_number': idx,
                    'column': col,
                    'issue_type': 'Missing Value',
                    'value': value
                })
            elif df[col].dtype in ['int64', 'float64']:
                mean = df[col].mean()
                std = df[col].std()
                if std > 0 and abs(value - mean) > std_threshold * std:
                    flagged_rows.append({
                        'row_number': idx,
                        'column': col,
                        'issue_type': 'Possible Outlier',
                        'value': value
                    })
    
    return pd.DataFrame(flagged_rows)

def clean_data(df, config):
    missing_threshold = config.get("missing_threshold", 50)
    standardize_text = config.get("standardize_text", True)
    
    before = df.shape[0]
    df = df.drop_duplicates()
    print(f"Removed {before - df.shape[0]} duplicate rows")
    
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    
    cols_to_drop = []
    for col in df.columns:
        missing_pct = df[col].isnull().mean() * 100
        if missing_pct > missing_threshold:
            cols_to_drop.append(col)
        elif missing_pct > 0:
            if df[col].dtype == 'object':
                df[col] = df[col].fillna(df[col].mode()[0])
            else:
                df[col] = df[col].fillna(df[col].median())
    
    if cols_to_drop:
        df = df.drop(columns=cols_to_drop)
        print(f"Dropped columns (too many missing): {cols_to_drop}")
    
    if standardize_text:
        for col in df.select_dtypes(include='object').columns:
            df[col] = df[col].str.strip().str.lower()
    
    return df


def validate_hr_rules(df):
    hr_issues = []
    
    # Rule 1: Age check (18-65 ke bahar galat hai)
    if 'age' in df.columns:
        invalid_age = df[(df['age'] < 18) | (df['age'] > 65)]
        for idx in invalid_age.index:
            hr_issues.append({
                'row_number': idx,
                'column': 'age',
                'issue_type': 'Invalid Age (outside 18-65)',
                'value': df.loc[idx, 'age']
            })
    
    # Rule 2: Department name standardize karna (agar column hai)
    if 'department' in df.columns:
        df['department'] = df['department'].replace({
            'human resources': 'hr',
            'h.r.': 'hr',
            'information technology': 'it'
        })
    
    return pd.DataFrame(hr_issues), df

def calculate_cleaning_accuracy(df, flagged_df):
    total_cells = df.shape[0] * df.shape[1]
    flagged_cells = len(flagged_df)
    
    clean_pct = ((total_cells - flagged_cells) / total_cells) * 100
    manual_pct = (flagged_cells / total_cells) * 100
    
    summary = {
        'total_cells': total_cells,
        'auto_cleaned_pct': round(clean_pct, 1),
        'needs_manual_review_pct': round(manual_pct, 1),
        'total_issues_found': flagged_cells
    }
    
    print(f"\n--- CLEANING ACCURACY ---")
    print(f"Auto-cleaned: {summary['auto_cleaned_pct']}%")
    print(f"Needs manual review: {summary['needs_manual_review_pct']}%")
    print(f"Total issues found: {summary['total_issues_found']}")
    
    return summary