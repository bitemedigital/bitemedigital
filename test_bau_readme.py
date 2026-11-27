"""Technische Selbsttests. Kein Ersatz für den echten Mensch-Durchlauf."""
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
import unittest
from urllib.error import HTTPError, URLError

import bau_readme as build


class Reply:
    status = 200

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class RegalTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((build.ROOT / "regal.yml").read_text())

    def check(self, text, opener):
        output = io.StringIO()
        with redirect_stdout(output):
            code = build.check_links(text, opener=opener)
        return code, output.getvalue()

    def test_head_and_duplicate_targets(self):
        calls = []

        def opener(request, timeout):
            calls.append((request.get_method(), request.full_url, timeout))
            return Reply()

        code, _ = self.check("[A](https://example.com) [B](https://example.com)", opener)
        self.assertEqual(code, 0)
        self.assertEqual(calls, [("HEAD", "https://example.com", 10)])

    def test_missing_target_fails(self):
        def opener(request, timeout):
            raise HTTPError(request.full_url, 404, "Missing", {}, None)

        code, output = self.check("[A](https://example.com)", opener)
        self.assertEqual(code, 1)
        self.assertIn("FEHLER: HTTP 404", output)

    def test_offline_and_blocked_are_not_success(self):
        errors = [URLError("offline"), TimeoutError("timeout")]
        errors += [HTTPError("https://example.com", n, "Blocked", {}, None) for n in (403, 405, 429, 503)]
        for error in errors:
            with self.subTest(error=error):
                def opener(request, timeout):
                    raise error

                code, output = self.check("[A](https://example.com)", opener)
                self.assertEqual(code, 2)
                self.assertIn("nicht geprüft", output)
                self.assertNotIn("erreichbar:", output)

    def test_missing_local_file_fails(self):
        code, output = self.check("[A](nicht-vorhanden.md)", None)
        self.assertEqual(code, 1)
        self.assertIn("FEHLT:", output)

    def test_date_and_asset_come_from_config(self):
        config = deepcopy(self.config)
        config["stand"] = "2027-01-02"
        config["pakete"][0]["download"] = "Neuer-Start.zip"
        text = build.render(config)
        self.assertIn("Stand 02.01.2027", text)
        self.assertIn("/releases/latest/download/Neuer-Start.zip", text)
        self.assertNotIn("KI-Start-Talents.zip", text)

    def test_all_active_packages_keep_mobile_link_limit(self):
        config = deepcopy(self.config)
        for entry in config["pakete"]:
            if entry["repo"]:
                entry["veroeffentlicht"] = True
                entry["download"] = entry["repo"] + ".zip"
        text = build.render(config)
        shelf = text.split("## Dein Regal\n", 1)[1].split("## In drei Schritten", 1)[0]
        for section in shelf.split("### ")[1:]:
            self.assertLessEqual(len(build.LINKS.findall(section)), 2)
        full_list = text.split("## Alle Pakete", 1)[1]
        for entry in config["pakete"]:
            if entry["veroeffentlicht"]:
                self.assertIn(build.download_url(entry), full_list)

    def test_hidden_entries_stay_hidden(self):
        text = build.render(self.config)
        for entry in self.config["pakete"]:
            if not entry["veroeffentlicht"]:
                self.assertNotIn(entry["name"], text)

    def test_invalid_configurations_fail(self):
        changes = [("veroeffentlicht", "true"), ("download", None),
                   ("download", "../file.zip"), ("repo", "https://example.com"),
                   ("zielgruppe", ["Unbekannt"]), ("name", "[Link](https://example.com)")]
        for key, value in changes:
            with self.subTest(key=key, value=value):
                config = deepcopy(self.config)
                config["pakete"][0][key] = value
                with self.assertRaises(ValueError):
                    build.render(config)


if __name__ == "__main__":
    unittest.main()
