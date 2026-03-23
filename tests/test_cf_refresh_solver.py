import unittest

from app.core.browser import normalize_browser_fingerprint
from app.core.config import Config
from app.services.cf_refresh import solver


class ExtractBrowserProfileTests(unittest.TestCase):
    def test_browser_normalizer_maps_future_chrome_to_generic_alias(self):
        self.assertEqual(normalize_browser_fingerprint("chrome146"), "chrome")

    def test_config_get_normalizes_proxy_browser(self):
        config = Config()
        config._config = {"proxy": {"browser": "chrome146"}}

        self.assertEqual(config.get("proxy.browser"), "chrome")

    def test_supported_chrome_version_is_preserved(self):
        user_agent = (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/136.0.0.0 Safari/537.36"
        )

        self.assertEqual(solver._extract_browser_profile(user_agent), "chrome136")

    def test_unsupported_chrome_version_falls_back_to_generic_chrome(self):
        user_agent = (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/146.0.0.0 Safari/537.36"
        )

        self.assertEqual(solver._extract_browser_profile(user_agent), "chrome")


if __name__ == "__main__":
    unittest.main()
