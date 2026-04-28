import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env if present
ROOT_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = ROOT_DIR / ".env"

if ENV_FILE.exists():
    load_dotenv(dotenv_path=ENV_FILE)


class Settings:
    """
    Central runtime settings loader.
    Priority:
    1. Behave userdata (passed in runtime)
    2. .env file
    3. Defaults
    """

    def __init__(self, userdata=None):
        userdata = userdata or {}

        self.base_url = self._get(
            userdata, "base_url",
            os.getenv("BASE_URL", "https://practice.qabrains.com")
        )

        self.browser = self._get(
            userdata, "browser",
            os.getenv("BROWSER", "chromium")
        )

        self.headless = self._to_bool(
            self._get(userdata, "headless", os.getenv("HEADLESS", "false"))
        )

        self.timeout = int(
            self._get(userdata, "timeout", os.getenv("TIMEOUT", "10000"))
        )

        self.slowmo = int(
            self._get(userdata, "slowmo", os.getenv("SLOWMO", "0"))
        )

        self.screenshot_on_fail = self._to_bool(
            self._get(
                userdata,
                "screenshot_on_fail",
                os.getenv("SCREENSHOT_ON_FAIL", "true")
            )
        )

        self.video = self._to_bool(
            self._get(userdata, "video", os.getenv("VIDEO", "false"))
        )

        self.trace = self._to_bool(
            self._get(userdata, "trace", os.getenv("TRACE", "false"))
        )

        self.username = os.getenv(
            "APP_USERNAME",
            "student@qabrains.com"
        )

        self.password = os.getenv(
            "APP_PASSWORD",
            "Password123"
        )

    def _get(self, userdata, key, default):
        return userdata.get(key, default)

    def _to_bool(self, value):
        return str(value).strip().lower() in ["1", "true", "yes", "y"]

    def as_dict(self):
        return {
            "base_url": self.base_url,
            "browser": self.browser,
            "headless": self.headless,
            "timeout": self.timeout,
            "slowmo": self.slowmo,
            "screenshot_on_fail": self.screenshot_on_fail,
            "video": self.video,
            "trace": self.trace,
            "username": self.username,
        }