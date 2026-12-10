from pathlib import Path
import sys
import webview


def get_html_path() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / "letter.html"
    return Path(__file__).resolve().parent / "letter.html"


class Api:
    def __init__(self):
        self._window = None

    def set_window(self, window):
        self._window = window

    def open_file(self):
        file_types = ("Tekstitiedostot (*.txt)", "Kaikki tiedostot (*.*)")
        result = self._window.create_file_dialog(
            webview.OPEN_DIALOG, allow_multiple=False, file_types=file_types
        )
        if result and len(result) > 0:
            path = result[0]
            with open(path, "r", encoding="utf-8") as f:
                return {"path": path, "content": f.read()}
        return None

    def save_file(self, path, content):
        if not path:
            return False
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return True

    def save_file_as(self, content):
        file_types = ("Tekstitiedostot (*.txt)",)
        result = self._window.create_file_dialog(
            webview.SAVE_DIALOG, save_filename="kirje.txt", file_types=file_types
        )
        if result:
            path = result if isinstance(result, str) else result[0]
            if not path.lower().endswith(".txt"):
                path += ".txt"
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            return path
        return None


if __name__ == "__main__":
    html_path = get_html_path()
    api = Api()
    window = webview.create_window(
        "Hakola Small Letter v0.1.0",
        url=html_path.as_uri(),
        js_api=api,
        maximized=True,
    )
    api.set_window(window)
    webview.start()