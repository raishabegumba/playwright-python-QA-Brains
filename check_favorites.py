from playwright.sync_api import sync_playwright

def check_favorites_messages():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to products page after login
            print('Navigating to login page...')
            page.goto('https://practice.qabrains.com/ecommerce/login')
            page.wait_for_load_state('networkidle')
            
            # Fill login form
            print('Filling login form...')
            page.fill('input[name="email"]', 'student@qabrains.com')
            page.fill('input[name="password"]', 'Password123')
            page.click('button[type="submit"]')
            page.wait_for_load_state('networkidle', timeout=10000)
            
            # Check current URL
            current_url = page.url
            print(f'Current URL after login: {current_url}')
            
            if 'login' not in current_url.lower():
                print('Successfully logged in')
                
                # Look for favorite buttons
                favorite_buttons = page.query_selector_all('button')
                print(f'Found {len(favorite_buttons)} buttons')
                
                # Try to find and click a favorite button (usually heart icon)
                for i, button in enumerate(favorite_buttons[:10]):
                    try:
                        # Check if button might be a favorite button
                        button_text = button.text_content()
                        class_attr = button.get_attribute('class')
                        aria_label = button.get_attribute('aria-label')
                        title = button.get_attribute('title')
                        
                        print(f'Button {i}: text="{button_text}", class="{class_attr}", aria-label="{aria_label}", title="{title}"')
                        
                        # Try clicking the 4th button (index 3) as that's what the code uses
                        if i == 3:
                            print(f'Clicking button {i} as favorite button...')
                            button.click()
                            page.wait_for_timeout(2000)
                            
                            # Check for any success messages
                            success_elements = page.query_selector_all('[class*="success"], [class*="toast"], [class*="alert"], [role="alert"]')
                            print(f'Found {len(success_elements)} potential success elements')
                            
                            for j, elem in enumerate(success_elements):
                                text = elem.text_content()
                                print(f'  Success element {j}: "{text}"')
                            
                            # Check for any text that might indicate success
                            all_text = page.text_content('body')
                            if 'favorite' in all_text.lower() or 'added' in all_text.lower():
                                print('Found favorite-related text in page')
                                # Look for specific elements
                                text_elements = page.query_selector_all('*:has-text("Added"), *:has-text("favorite"), *:has-text("success")')
                                for k, elem in enumerate(text_elements):
                                    text = elem.text_content()
                                    print(f'  Text element {k}: "{text}"')
                            
                            break
                    except Exception as e:
                        print(f'Error with button {i}: {e}')
                        continue
                
                # Take screenshot
                page.screenshot(path='favorites_debug.png', full_page=True)
                print('Screenshot saved as favorites_debug.png')
                
            else:
                print('Login failed')
                
        except Exception as e:
            print(f'Error occurred: {e}')
            page.screenshot(path='favorites_error.png')
            print('Error screenshot saved')
        
        finally:
            browser.close()

if __name__ == "__main__":
    check_favorites_messages()
