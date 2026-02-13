from playwright.sync_api import sync_playwright

def take_screenshot():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # чтобы видеть окно
        page = browser.new_page()
        page.goto("https://example.com", wait_until="load")
        page.screenshot(path="example.png", full_page=True)
        browser.close()

take_screenshot()
