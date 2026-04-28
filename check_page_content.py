from playwright.sync_api import sync_playwright

def check_page_content():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Use non-headless to see what's happening
        page = browser.new_page()
        
        try:
            # Navigate to products page after login
            print('Navigating to login page...')
            page.goto('https://practice.qabrains.com/ecommerce/login')
            page.wait_for_load_state('networkidle')
            print('Login page loaded')
            
            # Fill login form
            print('Filling login form...')
            page.fill('input[name="email"]', 'student@qabrains.com')
            page.fill('input[name="password"]', 'Password123')
            page.click('button[type="submit"]')
            
            # Wait for navigation
            print('Waiting for page after login...')
            page.wait_for_load_state('networkidle', timeout=10000)
            
            # Check current URL
            current_url = page.url
            print(f'Current URL after login: {current_url}')
            
            # Get page title
            title = page.title()
            print(f'Page title: {title}')
            
            # Check if we're on products page or still on login
            if 'login' in current_url.lower():
                print('Still on login page - login may have failed')
                # Check for error messages
                error_elements = page.query_selector_all('[class*="error"], [class*="alert"], [role="alert"]')
                for elem in error_elements:
                    print(f'Error found: {elem.text_content()}')
            else:
                print('Successfully navigated away from login')
                
                # Look for any navigation elements
                nav_elements = page.query_selector_all('nav, header, [role="navigation"]')
                print(f'Navigation elements found: {len(nav_elements)}')
                
                # Look for any links
                all_links = page.query_selector_all('a')
                print(f'Total links found: {len(all_links)}')
                
                # Show first few links
                for i, link in enumerate(all_links[:5]):
                    href = link.get_attribute('href')
                    text = link.text_content()
                    print(f'  Link {i}: {text} -> {href}')
            
            # Take screenshot
            page.screenshot(path='page_content_debug.png', full_page=True)
            print('Screenshot saved as page_content_debug.png')
            
        except Exception as e:
            print(f'Error occurred: {e}')
            page.screenshot(path='error_screenshot.png')
            print('Error screenshot saved')
        
        finally:
            browser.close()

if __name__ == "__main__":
    check_page_content()
