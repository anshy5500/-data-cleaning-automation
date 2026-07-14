from ingestion import load_from_file, load_from_database
from profiling import profile_data
from cleaning import clean_data, flag_issues, load_config, validate_hr_rules, calculate_cleaning_accuracy
from analysis import analyze_data
from export import export_clean_data, generate_quality_report, export_flagged_report, export_accuracy_summary
def run_pipeline(source_type, source_path_or_query, connection_string=None):
    config = load_config("config.json")
    
    if source_type == "file":
        df = load_from_file(source_path_or_query, chunk_size=config.get("chunk_size"))
    elif source_type == "database":
        df = load_from_database(connection_string, source_path_or_query)
    else:
        print("Invalid source type")
        return
    
    if df is None:
        return
    
    before_shape = df.shape
    report = profile_data(df)
    
    flagged_df = flag_issues(df, config)
    export_flagged_report(flagged_df, "output/flagged_issues.csv")
    accuracy_summary = calculate_cleaning_accuracy(df, flagged_df)
    export_accuracy_summary(accuracy_summary, "output/accuracy_summary.txt")
    
    df = clean_data(df, config)
    
    hr_issues_df, df = validate_hr_rules(df)
    if not hr_issues_df.empty:
        hr_issues_df.to_csv("output/hr_validation_issues.csv", index=False)
        print(f"HR-specific issues found: {len(hr_issues_df)} (saved to output/hr_validation_issues.csv)")
    
    analyze_data(df, "output")
    export_clean_data(df, "output/cleaned_data.csv")
    generate_quality_report(before_shape, df.shape, report, "output/quality_report.txt")

if __name__ == "__main__":
    run_pipeline("file", "Data/WA_Fn-UseC_-HR-Employee-Attrition.csv")