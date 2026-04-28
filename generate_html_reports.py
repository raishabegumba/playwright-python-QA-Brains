#!/usr/bin/env python3
import os
import sys
from pathlib import Path
from utils.html_report_generator import HTMLReportGenerator

def generate_html_reports():
    """Generate HTML reports from existing JSON results"""
    generator = HTMLReportGenerator()
    reports_dir = Path("reports")
    
    # Mapping of JSON files to HTML reports
    report_mappings = [
        ("smoke_test_results.json", "smoke_test_report.html", "Smoke Testing"),
        ("sanity_test_results.json", "sanity_test_report.html", "Sanity Testing"),
        ("regression_test_results.json", "regression_test_report.html", "Regression Testing"),
        ("cross_browser_firefox_results.json", "cross_browser_firefox_report.html", "Cross-Browser Testing (Firefox)"),
        ("parallel_test_results.json", "parallel_test_report.html", "Parallel Testing"),
        ("data_driven_test_results.json", "data_driven_test_report.html", "Data-Driven Testing"),
        ("comprehensive_master_results.json", "comprehensive_master_report.html", "Comprehensive Master Report")
    ]
    
    print("🔧 Generating HTML Reports...")
    
    for json_file, html_file, test_type in report_mappings:
        json_path = reports_dir / json_file
        html_path = reports_dir / html_file
        
        if json_path.exists():
            print(f"📊 Generating {test_type} HTML report...")
            success = generator.generate_report(str(json_path), str(html_path), test_type)
            if success:
                print(f"✅ {test_type} HTML report generated: {html_path}")
            else:
                print(f"❌ Failed to generate {test_type} HTML report")
        else:
            print(f"⏭️ {json_file} not found, skipping {test_type} report")
    
    print("🎉 HTML report generation completed!")

if __name__ == "__main__":
    generate_html_reports()
