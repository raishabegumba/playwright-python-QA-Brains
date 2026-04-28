from playwright.sync_api import sync_playwright

def test_post_login():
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
            
            print(f'URL after login: {page.url}')
            print(f'Page title: {page.title()}')
            
            # Check if we need to navigate to products page
            if 'login' in page.url.lower():
                print('Still on login page - checking for redirects')
                page.wait_for_timeout(2000)
                print(f'URL after wait: {page.url}')
            
            # Look for "Add to cart" button
            add_to_cart_buttons = page.query_selector_all('button:has-text("Add to cart")')
            print(f'Add to cart buttons found: {len(add_to_cart_buttons)}')
            
            # Look for any product-related elements
            product_elements = page.query_selector_all('[class*="product"], [class*="item"]')
            print(f'Product elements found: {len(product_elements)}')
            
            # Take screenshot
            page.screenshot(path='post_login_debug.png', full_page=True)
            print('Screenshot saved as post_login_debug.png')
            
        except Exception as e:
            print(f'Error: {e}')
            
        finally:
            browser.close()

if __name__ == "__main__":
    test_post_login()
