def export_clean_data(df, output_path):
    df.to_csv(output_path, index=False)
    print(f"Clean data saved to: {output_path}")

def export_flagged_report(flagged_df, output_path):
    if flagged_df.empty:
        print("No issues flagged - data looks clean!")
    else:
        flagged_df.to_csv(output_path, index=False)
        print(f"Flagged issues report saved to: {output_path} ({len(flagged_df)} issues found)")

def generate_quality_report(before_shape, after_shape, report, output_path):
    with open(output_path, 'w') as f:
        f.write("DATA QUALITY REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Rows before cleaning: {before_shape[0]}\n")
        f.write(f"Rows after cleaning: {after_shape[0]}\n")
        f.write(f"Duplicates removed: {report['duplicates']}\n\n")
        f.write("Missing values found (before cleaning):\n")
        for col, pct in report['missing_pct'].items():
            if pct > 0:
                f.write(f"  - {col}: {pct:.1f}%\n")
    print(f"Quality report saved to: {output_path}")
def export_accuracy_summary(summary, output_path):
    with open(output_path, 'w') as f:
        f.write("CLEANING ACCURACY SUMMARY\n")
        f.write("=" * 40 + "\n")
        f.write(f"Auto-cleaned: {summary['auto_cleaned_pct']}%\n")
        f.write(f"Needs manual review: {summary['needs_manual_review_pct']}%\n")
        f.write(f"Total issues flagged: {summary['total_issues_found']}\n\n")
        f.write("See 'flagged_issues.csv' for exact row/column locations of manual review items.\n")
    print(f"Accuracy summary saved to: {output_path}")