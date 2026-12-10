from playwright.sync_api import Page

from pages.base_page import BasePage
from ui.multi_web_element import MultiWebElement
from ui.web_element import WebElement


class InfiniteScrollPage(BasePage):
    TARGET_COUNT = 10
    MAX_ATTEMPTS = 30

    def __init__(self, page: Page):
        super().__init__(page)
        self.scroll_container = WebElement(
            page=page,
            locator=page.locator(".scroll"),
            description="Scroll container",
        )
        self.paragraphs = MultiWebElement(
            page=page,
            locator=page.locator(".jscroll-added"),
            description="Paragraphs",
        )

    def get_count(self) -> int:
        return self.paragraphs.count()

    def scroll_until_at_least(self, target: int = TARGET_COUNT) -> None:
        for _ in range(self.MAX_ATTEMPTS):
            before = self.get_count()
            if before >= target:
                return

            self.paragraphs.last().scroll_into_view()
            self.paragraphs.nth(before).wait_for_attached()

        raise ValueError(
            f"Не набрали {target} абзацев за {self.MAX_ATTEMPTS} попыток. "
            f"Сейчас: {self.get_count()}"
        )
