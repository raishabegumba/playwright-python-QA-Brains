import requests

def test_urls():
    base_urls = [
        "https://practice.qabrains.com",
        "https://practice.qabrains.com/ecommerce",
        "https://practice.qabrains.com/ecommerce/login"
    ]
    
    for url in base_urls:
        try:
            print(f"Testing: {url}")
            response = requests.get(url, timeout=10)
            print(f"  Status: {response.status_code}")
            print(f"  Title: {response.text.split('<title>')[1].split('</title>')[0] if '<title>' in response.text else 'No title'}")
            print()
        except Exception as e:
            print(f"  Error: {e}")
            print()

if __name__ == "__main__":
    test_urls()
