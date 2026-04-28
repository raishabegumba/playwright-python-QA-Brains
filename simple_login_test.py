from playwright.sync_api import sync_playwright

def simple_login_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            # Navigate to login page
            page.goto('https://practice.qabrains.com/ecommerce/login')
            page.wait_for_load_state('networkidle')
            
            # Test with valid credentials first
            print('Testing valid login...')
            page.fill('input[name="email"]', 'student@qabrains.com')
            page.fill('input[name="password"]', 'Password123')
            page.click('button[type="submit"]')
            page.wait_for_timeout(3000)
            
            print(f'URL after valid login: {page.url}')
            
            if 'login' in page.url.lower():
                print('Valid login failed - checking errors...')
                # Look for any visible text
                body_text = page.text_content('body')
                print('Page content preview:')
                print(body_text[:500])
            else:
                print('Valid login successful!')
                return
            
        except Exception as e:
            print(f'Error: {e}')
            
        finally:
            browser.close()

if __name__ == "__main__":
    simple_login_test()
