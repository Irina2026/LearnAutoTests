from playwright.sync_api import Page

from pages.frames_page import FramesPage


def test_nested_frames(managed_page: Page):
    managed_page.goto("/nested_frames")
    frames = FramesPage(managed_page)

    left = frames.get_left_text()
    assert left == "LEFT", f"Левый фрейм: ожидалось 'LEFT', получено '{left}'"

    right = frames.get_right_text()
    assert right == "RIGHT", f"Правый фрейм: ожидалось 'RIGHT', получено '{right}'"

    bottom = frames.get_bottom_text()
    assert bottom == "BOTTOM", f"Нижний фрейм: ожидалось 'BOTTOM', получено '{bottom}'"

    middle = frames.get_middle_text()
    assert middle == "MIDDLE", f"Центральный фрейм: ожидалось 'MIDDLE', получено '{middle}'"
