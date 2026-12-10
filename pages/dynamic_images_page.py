from playwright.sync_api import Page

from pages.base_page import BasePage
from ui.multi_web_element import MultiWebElement


class DynamicImagesPage(BasePage):
    DEFAULT_MAX_REFRESHES = 30

    def __init__(self, page: Page):
        super().__init__(page)
        # .example img — 3 нужных картинки, если просто img, то цепляет лого гитхаба сверху
        self.avatars = MultiWebElement(
            page=page,
            locator=page.locator(".example img"),
            description="Avatars",
        )

    def get_srcs(self) -> list[str]:
        """Возвращает список всех аватарок"""
        return [img.get_attribute("src") for img in self.avatars]

    def has_duplicate(self) -> bool:

        srcs = self.get_srcs()
        return len(set(srcs)) < len(srcs)

    def refresh_until_duplicate(
            self,
            max_refreshes: int = DEFAULT_MAX_REFRESHES,
    ) -> None:

        for _ in range(max_refreshes):
            if self.has_duplicate():
                return
            self.page_actions.reload()

        raise ValueError(
            f"Нет пары за {max_refreshes} обновлений. srcs: {self.get_srcs()}"
        )
