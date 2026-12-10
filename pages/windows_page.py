from playwright.sync_api import Page

from pages.base_page import BasePage
from ui.web_element import WebElement


class WindowsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.link = WebElement(page=page,
                               locator=self.page.get_by_role("link", name="Click Here"),
                               description="Link button")

    def click_here_and_get_new_tab(self) -> Page:
        """Клик по 'Click Here' → дождаться новой вкладки → вернуть её Page."""
        with self.page.context.expect_page() as new_page_info:  # дождаться открытия expect page
            self.link.click()  # нажать ссылку
        new_tab = new_page_info.value  # это то, что вернул __enter__(), не сама вкладка, а объект-обертка до value
        new_tab.wait_for_load_state()  # дождаться загрузки страницы в новой вкладке
        return new_tab

    def get_heading(self, tab: Page) -> str:
        heading = WebElement(
            page=tab,
            locator=tab.get_by_role("heading", name="New Window", exact=True),
            description="New window heading",
        )
        return heading.get_inner_text().strip()
