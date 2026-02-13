from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://example.com", wait_until="load")
        print("TITLE =", page.title())

        page.get_by_role("link").click()
        page.wait_for_load_state("load")

        print("URL =", page.url)

        browser.close()

run()

