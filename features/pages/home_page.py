from playwright.sync_api import Page, expect

class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.successful_heading = page.get_by_role("heading", name = "Login Successful")
        self.upgrade_button = page.get_by_role("button", name = "Upgrade")


    def is_successful_heading_visible(self) -> bool:
        return expect(self.successful_heading).to_be_visible()

   