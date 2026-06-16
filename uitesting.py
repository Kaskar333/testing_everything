from playwright.sync_api import sync_playwright



def test__login(page):
    email = page.locator('#email').is_visible()
    page.locator('#email').fill('admin@admin.com')

    password = page.locator('#password').is_visible()
    page.locator('#password').fill('admin123')

    button = page.locator('#submitLoginBtn').is_enabled()
    page.locator('#submitLoginBtn').click()

    assert page.title() == 'QA Practice | Learn with RV'


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(20000)
    page.goto("https://qa-practice.netlify.app/auth_ecommerce")
    test__login(page)
    browser.close()



