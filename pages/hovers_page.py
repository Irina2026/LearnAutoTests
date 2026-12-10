from playwright.sync_api import Page

from pages.base_page import BasePage
from ui.multi_web_element import MultiWebElement


class HoversPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        """Ведет себя как коллекция карточек"""
        self.all_cards = MultiWebElement(page=page,
                                         locator=self.page.locator(".figure"),  # все элементы с этим классом
                                         description="All cards",
                                         )

    def get_count(self) -> int:
        """Возвращает количество карточек figure"""
        return self.all_cards.count()

    def hover_avatar(self, index: int) -> None:
        """Навести мышку на аватарку карточки с номером index."""
        self.all_cards.nth(index).find("img").hover()

    def get_name(self, index: int) -> str:
        """Прочитать текст <h5> внутри .figcaption карточки index."""
        return (
            self.all_cards
            .nth(index)
            .find(".figcaption h5")
            .get_inner_text()
        )

    def is_caption_visible(self, index: int) -> bool:
        """Виден ли блок с именем (он виден только при hover)."""
        return self.all_cards.nth(index).find(".figcaption").is_visible()
