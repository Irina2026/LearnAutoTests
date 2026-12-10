from playwright.sync_api import Page

from pages.dynamic_images_page import DynamicImagesPage


def test_dynamic_content(managed_page: Page):
    managed_page.goto("/dynamic_content")
    page = DynamicImagesPage(managed_page)

    page.refresh_until_duplicate()  # упадёт, если пары нет за N обновлений

    # Здесь можно полностью убрать assert и работать будет также. бывают тесты без явных проверок?
    assert page.has_duplicate(), "refresh_until_duplicate вернулся без исключения, но has_duplicate() == False — "
    "вероятно, сломан метод"
