from playwright.sync_api import Page

from pages.base_page import BasePage
from ui import WebElement


class BasicAuthorization(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.success_text = WebElement(page=page, locator=
        self.page.locator(".example p"),

                                       description="Basic Auth -> Success message",
                                       )

    def get_success_text(self) -> str:
        return self.success_text.get_inner_text()
