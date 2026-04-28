from playwright.sync_api import sync_playwright

def check_login_errors():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to login page
            page.goto('https://practice.qabrains.com/ecommerce/login')
            page.wait_for_load_state('networkidle')
            
            # Test invalid credentials
            print('Testing invalid login...')
            page.fill('input[name="email"]', 'test@qabrains.com')
            page.fill('input[name="password"]', 'Password123')
            page.click('button[type="submit"]')
            page.wait_for_timeout(2000)
            
            # Check for error elements
            error_elements = page.query_selector_all('[class*="error"], [class*="red"], [class*="alert"], [role="alert"]')
            print(f'Error elements found: {len(error_elements)}')
            
            for i, elem in enumerate(error_elements):
                try:
                    text = elem.text_content()
                    tag = elem.tag_name
                    class_attr = elem.get_attribute('class')
                    print(f'  Error {i}: tag={tag}, class={class_attr}')
                    print(f'    Text: "{text}"')
                except:
                    print(f'  Error {i}: Could not get text')
            
            # Check for any text containing error-related words
            page_text = page.text_content('body')
            error_keywords = ['incorrect', 'invalid', 'error', 'failed', 'wrong']
            
            for keyword in error_keywords:
                if keyword in page_text.lower():
                    print(f'Found keyword "{keyword}" in page')
                    # Extract surrounding context
                    lines = page_text.split('\n')
                    for line in lines:
                        if keyword in line.lower():
                            print(f'  Context: {line.strip()}')
            
            # Take screenshot
            page.screenshot(path='login_errors_debug.png', full_page=True)
            print('Screenshot saved as login_errors_debug.png')
            
        except Exception as e:
            print(f'Error: {e}')
            
        finally:
            browser.close()

if __name__ == "__main__":
    check_login_errors()
