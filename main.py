from pathlib import Path

from playwright.sync_api import sync_playwright


def load_credentials() -> tuple[str, str]:
    credentials_path = Path(__file__).with_name("credentials.txt")
    if not credentials_path.is_file():
        raise FileNotFoundError(
            f"Create {credentials_path} with email=... and password=... lines."
        )

    lines = credentials_path.read_text(encoding="utf-8").splitlines()
    if (
        len(lines) != 2
        or not lines[0].startswith("email=")
        or not lines[1].startswith("password=")
    ):
        raise ValueError(
            "credentials.txt must contain email=... on the first line "
            "and password=... on the second line."
        )

    email = lines[0].partition("=")[2]
    password = lines[1].partition("=")[2]
    if not email or not password:
        raise ValueError("Set both email and password in credentials.txt.")

    return email, password


def main() -> None:
    email, password = load_credentials()

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://register.emb.gov.ph/smr/login", wait_until="domcontentloaded")

        # User Login Page
        page.pause()
        page.locator("#user_type").first.click()
        page.get_by_role("textbox", name="Enter your username").fill(email)
        page.get_by_role("textbox", name="Enter your password").fill(password)
        page.get_by_role("button", name="LOGIN").click()
        
        # SMR Dashboard Page
        page.get_by_role("link", name="Create SMR").click()
        page.locator("#facility_id").click()

        page.pause()

        browser.close()


if __name__ == "__main__":
    main()
