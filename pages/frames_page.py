from playwright.sync_api import FrameLocator, Page

from pages.base_page import BasePage
from ui.web_element import WebElement


class FramesPage(BasePage):
    TOP = 'frame[name="frame-top"]'
    BOTTOM = 'frame[name="frame-bottom"]'

    def __init__(self, page: Page):
        super().__init__(page)
        self.top_frame: FrameLocator = self.page.frame_locator(self.TOP)
        self.bottom_frame: FrameLocator = self.page.frame_locator(self.BOTTOM)

    def get_left_text(self) -> str:
        return self._top_child_body("frame-left").get_inner_text().strip()

    def get_middle_text(self) -> str:
        return self._top_child_body("frame-middle").get_inner_text().strip()

    def get_right_text(self) -> str:
        return self._top_child_body("frame-right").get_inner_text().strip()

    def get_bottom_text(self) -> str:
        return self._bottom_body().get_inner_text().strip()

    def _top_child_body(self, frame_name: str) -> WebElement:
        """Body внутри frame-left/middle/right, вложенного в frame-top."""
        locator = (
            self.top_frame
            .frame_locator(f'frame[name="{frame_name}"]')
            .locator("body")
        )
        return WebElement(
            page=self.page,
            locator=locator,
            description=f"Body of {frame_name}",
        )

    def _bottom_body(self) -> WebElement:
        """Body внутри нижнего фрейма."""
        locator = self.bottom_frame.locator("body")
        return WebElement(
            page=self.page,
            locator=locator,
            description="Bottom frame body",
        )
