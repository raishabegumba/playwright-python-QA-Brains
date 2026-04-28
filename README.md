# QA Brains E-commerce BDD Automation Framework

A production-grade, enterprise-ready Playwright + Python + Behave BDD Automation Framework for testing the QA Brains e-commerce application.

## 🏗️ Framework Architecture

```
project/
├── features/
│   ├── environment.py              # Test hooks and setup
│   └── web/
│       ├── login.feature          # Login page test scenarios
│       ├── home.feature           # Home/product page test scenarios
│       └── checkout.feature       # Checkout page test scenarios
├── steps/
│   └── web/
│       ├── login_steps.py         # Login step definitions
│       ├── home_steps.py          # Home page step definitions
│       └── checkout_steps.py      # Checkout step definitions
├── pages/
│   ├── base_page.py               # Base page with reusable methods
│   ├── login_page.py              # Login page object model
│   ├── home_page.py               # Home page object model
│   └── checkout_page.py           # Checkout page object model
├── core/
│   └── config.py                  # Configuration management
├── utils/
│   ├── logger.py                  # Custom logging system
│   └── helpers.py                 # Utility helper functions
├── data/
│   └── test_data.json             # Test data management
├── reports/                       # Test reports and screenshots
├── requirements.txt                # Python dependencies
├── behave.ini                     # Behave configuration
└── README.md                      # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js (for Playwright browsers)
- Git

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd qa-brains
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers:**
   ```bash
   playwright install
   ```

5. **Verify installation:**
   ```bash
   behave --version
   playwright --version
   ```

## 🎯 Test Application

- **URL:** https://practice.qabrains.com/ecommerce/login
- **Valid Emails:** student@qabrains.com, test@qabrains.com, practice@qabrains.com
- **Valid Password:** Password123

## 🏃‍♂️ Run Commands

### Run All Tests
```bash
behave
```

### Run Smoke Tests Only
```bash
behave --tags=@smoke
```

### Run Regression Tests Only
```bash
behave --tags=@regression
```

### Run Negative Tests Only
```bash
behave --tags=@negative
```

### Run Edge Cases Only
```bash
behave --tags=@edge
```

### Run Single Feature File
```bash
behave features/web/login.feature
behave features/web/home.feature
behave features/web/checkout.feature
```

### Run with HTML Report
```bash
behave --format=html --format-report=reports/test_report.html
```

### Run with JUnit XML Report
```bash
behave --format=junit --junit --junit-directory=reports
```

### Run with Verbose Output
```bash
behave -v
```

### Run with Custom Configuration
```bash
behave -c behave.ini
```

### Run in Headed Mode
```bash
BROWSER_HEADLESS=false behave
```

### Run with Slow Mode
```bash
BROWSER_SLOWMO=1000 behave
```

### Run with Custom Timeout
```bash
BROWSER_TIMEOUT=60000 behave
```

## 📊 Test Coverage

### Login Page Tests
- ✅ Valid credentials login
- ✅ Multiple valid users
- ✅ Invalid email format
- ✅ Wrong password
- ✅ Empty fields validation
- ✅ SQL injection attempts
- ✅ XSS payload attempts
- ✅ Uppercase email handling
- ✅ Leading/trailing spaces
- ✅ Very long inputs
- ✅ Special characters

### Home/Product Page Tests
- ✅ Product list visibility
- ✅ Add to cart functionality
- ✅ Cart counter updates
- ✅ Multiple products addition
- ✅ Direct access protection
- ✅ Rapid clicking scenarios
- ✅ User menu functionality
- ✅ Logout flow
- ✅ Responsive design
- ✅ Accessibility features

### Checkout Page Tests
- ✅ Successful checkout flow
- ✅ Form validation
- ✅ Empty field validation
- ✅ Special character handling
- ✅ Maximum length inputs
- ✅ Order confirmation
- ✅ Page refresh scenarios
- ✅ Navigation scenarios
- ✅ Accessibility compliance

## 🔧 Configuration

### Environment Variables
```bash
# Browser Configuration
BROWSER_HEADLESS=false          # Run in headed mode
BROWSER_SLOWMO=0               # Slow mode in milliseconds
BROWSER_TIMEOUT=30000           # Default timeout in milliseconds

# Logging
LOG_LEVEL=INFO                  # DEBUG, INFO, WARNING, ERROR
```

### Test Data Configuration
Edit `data/test_data.json` to modify:
- Valid credentials
- Invalid credentials
- Edge case data
- Error messages
- Success messages

## 📝 Test Reports

After test execution, reports are generated in the `reports/` directory:

- **test.log:** Detailed execution log
- **screenshots/:** Failure and error screenshots
- **test_summary.json:** Execution summary
- **test_report.html:** HTML report (if generated)
- **junit/:** JUnit XML reports (if generated)

## 🔍 Page Object Model

### BasePage
Contains reusable Playwright wrapper methods:
- `navigate()`
- `click()`
- `fill()`
- `assert_visible()`
- `wait_for_visible()`
- `assert_text_contains()`
- `get_current_url()`
- And many more...

### Page Classes
- **LoginPage:** Login page interactions and validations
- **HomePage:** Product listing and cart operations
- **CheckoutPage:** Checkout form and order completion

## 🐛 Debugging

### Screenshots on Failure
Automatic screenshots are captured on test failures and saved to `reports/screenshots/`.

### Logging
Comprehensive logging is implemented with different levels:
- Test execution flow
- Step-by-step actions
- Error messages
- Debug information

### Debug Mode
Run with debug logging:
```bash
LOG_LEVEL=DEBUG behave
```

## 🎨 Best Practices Implemented

1. **Page Object Model:** Strict separation of test logic and page interactions
2. **BDD Framework:** Gherkin syntax for readable test scenarios
3. **Configuration Management:** Centralized configuration with environment variables
4. **Logging System:** Comprehensive logging with different levels
5. **Error Handling:** Robust error handling and recovery
6. **Test Data Management:** JSON-based test data management
7. **Reporting:** Multiple report formats (HTML, JUnit, JSON)
8. **Accessibility:** Accessibility testing considerations
9. **Cross-browser:** Playwright supports multiple browsers
10. **CI/CD Ready:** Framework designed for CI/CD integration

## 🔒 Security Testing

The framework includes security test scenarios:
- SQL injection attempts
- XSS payload testing
- Authentication bypass attempts
- Input validation testing

## 📱 Responsive Testing

Tests include responsive design validation:
- Mobile viewport testing
- Tablet viewport testing
- Desktop viewport testing

## ♿ Accessibility Testing

Accessibility compliance checks:
- ARIA label verification
- Keyboard navigation testing
- Color contrast validation
- Heading structure verification

## 🚀 CI/CD Integration

### GitHub Actions Example
```yaml
name: Run Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.8
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        playwright install
    - name: Run tests
      run: behave --tags=@smoke --format=junit
    - name: Upload reports
      uses: actions/upload-artifact@v2
      with:
        name: test-reports
        path: reports/
```

### Docker Support
```dockerfile
FROM python:3.8-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt
RUN playwright install chromium

COPY . .

CMD ["behave", "--tags=@smoke"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## 📞 Support

For issues and questions:
- Check the logs in `reports/test.log`
- Review screenshots in `reports/screenshots/`
- Verify configuration in `core/config.py`
- Check test data in `data/test_data.json`

## 📄 License

This project is licensed under the MIT License.

## 🎯 Framework Highlights

- ✅ **Production Ready:** Enterprise-grade architecture
- ✅ **Scalable:** Easy to extend and maintain
- ✅ **Comprehensive:** Full test coverage of e-commerce flows
- ✅ **Maintainable:** Clean code structure and documentation
- ✅ **Reliable:** Robust error handling and recovery
- ✅ **Fast:** Optimized test execution with parallel support
- ✅ **Secure:** Includes security testing scenarios
- ✅ **Accessible:** Accessibility compliance testing
- ✅ **CI/CD Ready:** Designed for automated pipelines

---

**Happy Testing! 🚀**
