from playwright.sync_api import sync_playwright

def test_favorites_message():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to login page
            page.goto('https://practice.qabrains.com/ecommerce/login')
            page.wait_for_load_state('networkidle')
            
            # Login
            page.fill('input[name="email"]', 'student@qabrains.com')
            page.fill('input[name="password"]', 'Password123')
            page.click('button[type="submit"]')
            page.wait_for_timeout(3000)
            
            # Look for favorite buttons and click one
            buttons = page.query_selector_all('button')
            print(f'Found {len(buttons)} buttons')
            
            # Try clicking the 4th button (index 3) as used in code
            if len(buttons) > 3:
                print('Clicking favorite button...')
                buttons[3].click()
                page.wait_for_timeout(2000)
                
                # Look for any success indicators
                success_elements = page.query_selector_all('[class*="success"], [class*="toast"], [class*="notification"]')
                print(f'Success elements: {len(success_elements)}')
                
                for elem in success_elements:
                    text = elem.text_content()
                    print(f'Success text: "{text}"')
                
                # Check for any text containing success/favorite keywords
                page_text = page.text_content('body')
                if 'favorite' in page_text.lower() or 'added' in page_text.lower():
                    print('Found favorite/added keywords in page')
                    # Look for specific elements
                    text_elements = page.query_selector_all('*:has-text("Added"), *:has-text("favorite"), *:has-text("success")')
                    for elem in text_elements:
                        text = elem.text_content()
                        print(f'Text element: "{text}"')
                
                # Take screenshot
                page.screenshot(path='favorites_message_debug.png', full_page=True)
                print('Screenshot saved')
            
        except Exception as e:
            print(f'Error: {e}')
            
        finally:
            browser.close()

if __name__ == "__main__":
    test_favorites_message()
