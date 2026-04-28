from playwright.sync_api import sync_playwright

def check_cart_elements():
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
        print('=== Checking for cart elements ===')
        
        # Check for #cart
        cart_element = page.query_selector('#cart')
        print(f'#cart element found: {cart_element is not None}')
        
        # Check for cart in href
        cart_links = page.query_selector_all('a[href*="cart"]')
        print(f'Cart links found: {len(cart_links)}')
        for i, link in enumerate(cart_links):
            print(f'  Link {i}: {link.get_attribute("href")}')
        
        # Check for any element with cart text
        cart_text_elements = page.query_selector_all('*:has-text("cart")')
        print(f'Elements with "cart" text: {len(cart_text_elements)}')
        
        # Check for badge or basket elements
        badge_elements = page.query_selector_all('[class*="badge"], [class*="cart"], [id*="cart"]')
        print(f'Badge/Cart class/id elements: {len(badge_elements)}')
        for i, elem in enumerate(badge_elements):
            print(f'  Element {i}: tag={elem.tag_name}, class={elem.get_attribute("class")}, id={elem.get_attribute("id")}')
        
        # Try to find any clickable elements that might be cart
        clickable_elements = page.query_selector_all('button, a, [role="button"]')
        print(f'Total clickable elements: {len(clickable_elements)}')
        
        # Look for elements with specific attributes
        cart_like_elements = page.query_selector_all('[data-testid*="cart"], [aria-label*="cart"], [title*="cart"]')
        print(f'Cart-like elements: {len(cart_like_elements)}')
        
        browser.close()

if __name__ == "__main__":
    check_cart_elements()
