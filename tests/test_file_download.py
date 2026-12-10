from pathlib import Path

from playwright.sync_api import Page

from pages.file_download_page import FileDownloadPage


def test_download_third_file(managed_page: Page, tmp_path: Path):
    managed_page.goto("/download")
    page = FileDownloadPage(managed_page)

    expected_name = page.get_file_name_by_index(3)

    download = page.download_file_by_index(3)
    # download.suggested_filename — имя, которое сервер прислал при скачивании
    assert download.suggested_filename == expected_name, (
        f"Имя скачанного файла: ожидалось {expected_name}, "
        f"получено {download.suggested_filename}"
    )
