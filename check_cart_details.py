from playwright.sync_api import sync_playwright

def check_cart_details():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Navigate to products page after login
        page.goto('https://practice.qabrains.com/ecommerce/login')
        page.fill('input[name="email"]', 'student@qabrains.com')
        page.fill('input[name="password"]', 'Password123')
        page.click('button[type="submit"]')
        page.wait_for_load_state('networkidle')
        
        # Check for cart-related elements
        print('=== Checking cart text elements details ===')
        
        # Get elements with cart text
        cart_text_elements = page.query_selector_all('*:has-text("cart")')
        print(f'Elements with "cart" text: {len(cart_text_elements)}')
        
        for i, elem in enumerate(cart_text_elements[:10]):  # Show first 10
            try:
                text = elem.text_content()
                tag = elem.tag_name
                class_attr = elem.get_attribute('class')
                id_attr = elem.get_attribute('id')
                href = elem.get_attribute('href')
                print(f'  {i}: tag={tag}, text="{text}", class={class_attr}, id={id_attr}, href={href}')
            except:
                print(f'  {i}: Could not get details')
        
        # Take a screenshot to see the page
        page.screenshot(path='products_page_debug.png')
        print('Screenshot saved as products_page_debug.png')
        
        browser.close()

if __name__ == "__main__":
    check_cart_details()
