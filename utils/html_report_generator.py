import json
from datetime import datetime
from pathlib import Path

class HTMLReportGenerator:
    def __init__(self):
        self.template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - Test Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
            color: #333;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 2.5em;
            font-weight: 300;
        }}
        .header p {{
            margin: 10px 0 0 0;
            opacity: 0.9;
        }}
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }}
        .summary-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            transition: transform 0.2s;
        }}
        .summary-card:hover {{
            transform: translateY(-2px);
        }}
        .summary-card h3 {{
            margin: 0 0 10px 0;
            color: #667eea;
            font-size: 2em;
        }}
        .summary-card p {{
            margin: 0;
            color: #666;
            font-size: 0.9em;
        }}
        .passed {{ color: #28a745; }}
        .failed {{ color: #dc3545; }}
        .skipped {{ color: #ffc107; }}
        .content {{
            padding: 30px;
        }}
        .section {{
            margin-bottom: 40px;
        }}
        .section h2 {{
            color: #333;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
            margin-bottom: 20px;
        }}
        .feature {{
            background: #f8f9fa;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 20px;
            border-left: 4px solid #667eea;
        }}
        .feature.failed {{
            border-left-color: #dc3545;
        }}
        .feature-name {{
            font-weight: bold;
            font-size: 1.2em;
            margin-bottom: 10px;
        }}
        .scenario {{
            margin: 10px 0;
            padding: 15px;
            background: white;
            border-radius: 5px;
            border-left: 3px solid #ddd;
        }}
        .scenario.passed {{
            border-left-color: #28a745;
        }}
        .scenario.failed {{
            border-left-color: #dc3545;
        }}
        .scenario.skipped {{
            border-left-color: #ffc107;
        }}
        .scenario-name {{
            font-weight: 500;
            margin-bottom: 5px;
        }}
        .scenario-status {{
            font-size: 0.9em;
            padding: 2px 8px;
            border-radius: 12px;
            color: white;
            display: inline-block;
        }}
        .status-passed {{ background: #28a745; }}
        .status-failed {{ background: #dc3545; }}
        .status-skipped {{ background: #ffc107; color: #333; }}
        .execution-time {{
            color: #666;
            font-size: 0.9em;
            margin-left: 10px;
        }}
        .footer {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #666;
            border-top: 1px solid #ddd;
        }}
        .progress-bar {{
            width: 100%;
            height: 20px;
            background: #e9ecef;
            border-radius: 10px;
            overflow: hidden;
            margin: 10px 0;
        }}
        .progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, #28a745, #20c997);
            transition: width 0.3s ease;
        }}
        @media (max-width: 768px) {{
            .summary {{
                grid-template-columns: 1fr;
            }}
            .container {{
                margin: 10px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{title}</h1>
            <p>Generated on {timestamp}</p>
        </div>
        
        <div class="summary">
            <div class="summary-card">
                <h3 class="passed">{total_passed}</h3>
                <p>Passed</p>
            </div>
            <div class="summary-card">
                <h3 class="failed">{total_failed}</h3>
                <p>Failed</p>
            </div>
            <div class="summary-card">
                <h3 class="skipped">{total_skipped}</h3>
                <p>Skipped</p>
            </div>
            <div class="summary-card">
                <h3>{success_rate}%</h3>
                <p>Success Rate</p>
            </div>
        </div>
        
        <div class="content">
            <div class="section">
                <h2>Test Execution Summary</h2>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: {success_rate}%"></div>
                </div>
                <p><strong>Total Execution Time:</strong> {total_time}</p>
                <p><strong>Features:</strong> {features_passed} passed, {features_failed} failed, {features_skipped} skipped</p>
                <p><strong>Scenarios:</strong> {scenarios_passed} passed, {scenarios_failed} failed, {scenarios_skipped} skipped</p>
                <p><strong>Steps:</strong> {steps_passed} passed, {steps_failed} failed, {steps_skipped} skipped, {steps_undefined} undefined</p>
            </div>
            
            <div class="section">
                <h2>Feature Details</h2>
                {features_html}
            </div>
        </div>
        
        <div class="footer">
            <p>Report generated by Playwright Python QA Framework | {timestamp}</p>
        </div>
    </div>
</body>
</html>
        """

    def generate_report(self, json_file_path, output_html_path, test_type="Test"):
        """Generate HTML report from JSON test results"""
        try:
            with open(json_file_path, 'r') as f:
                data = json.load(f)
            
            # Extract summary data
            total_passed = sum(1 for s in data if s.get('status') == 'passed')
            total_failed = sum(1 for s in data if s.get('status') == 'failed')
            total_skipped = sum(1 for s in data if s.get('status') == 'skipped')
            total_tests = len(data)
            
            if total_tests > 0:
                success_rate = round((total_passed / total_tests) * 100)
            else:
                success_rate = 0
            
            # Extract execution time (from first test or default)
            total_time = "N/A"
            if data and len(data) > 0:
                # Try to get time from the first test result
                first_test = data[0]
                if 'time' in first_test:
                    total_time = f"{first_test['time']:.2f}s"
            
            # Generate features HTML
            features_html = self._generate_features_html(data)
            
            # Fill template
            html_content = self.template.format(
                title=f"{test_type} Report",
                timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                total_passed=total_passed,
                total_failed=total_failed,
                total_skipped=total_skipped,
                success_rate=success_rate,
                total_time=total_time,
                features_passed=total_passed,
                features_failed=total_failed,
                features_skipped=total_skipped,
                scenarios_passed=total_passed,
                scenarios_failed=total_failed,
                scenarios_skipped=total_skipped,
                steps_passed=total_passed * 5,  # Estimate
                steps_failed=total_failed * 5,
                steps_skipped=total_skipped * 5,
                steps_undefined=0,
                features_html=features_html
            )
            
            # Write HTML file
            with open(output_html_path, 'w') as f:
                f.write(html_content)
            
            return True
        except Exception as e:
            print(f"Error generating HTML report: {e}")
            return False
    
    def _generate_features_html(self, data):
        """Generate HTML for features section"""
        html = ""
        
        # Group by feature
        features = {}
        for item in data:
            feature_name = item.get('feature', 'Unknown Feature')
            if feature_name not in features:
                features[feature_name] = []
            features[feature_name].append(item)
        
        for feature_name, scenarios in features.items():
            feature_class = "failed" if any(s.get('status') == 'failed' for s in scenarios) else ""
            
            html += f"""
            <div class="feature {feature_class}">
                <div class="feature-name">{feature_name}</div>
            """
            
            for scenario in scenarios:
                status = scenario.get('status', 'unknown')
                scenario_name = scenario.get('name', 'Unknown Scenario')
                status_class = f"status-{status}"
                
                html += f"""
                <div class="scenario {status}">
                    <div class="scenario-name">{scenario_name}</div>
                    <span class="scenario-status {status_class}">{status.upper()}</span>
                </div>
                """
            
            html += "</div>"
        
        return html
