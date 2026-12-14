"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import xml.etree.ElementTree as ET
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def packages(path, name):
    root = ET.parse(ROOT / path)
    return [entry.get("version") or entry.get("Version") for entry in root.iter()
            if (entry.get("id") or entry.get("Include")) == name]


def references(path, package):
    project = ET.parse(ROOT / path)
    pattern = rf"[\\/]packages[\\/]{re.escape(package)}\.(\d+(?:\.\d+)+)[\\/]"
    return [match[1] for entry in project.findall(".//{*}HintPath")
            if (match := re.search(pattern, entry.text, re.IGNORECASE))]


class DependencySecurity(unittest.TestCase):
    def test_acme_billing_web_jquery(self):
        values = packages("Acme.Billing.Web/packages.config", "jQuery")
        self.assertTrue(values, "Missing Acme.Billing.Web jQuery")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.7.1"))

    def test_acme_billing_web_jquery_validation(self):
        values = packages("Acme.Billing.Web/packages.config", "jQuery.Validation")
        self.assertTrue(values, "Missing Acme.Billing.Web jQuery.Validation")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.21.0"))

    def test_acme_billing_web_microsoft_owin(self):
        values = packages("Acme.Billing.Web/packages.config", "Microsoft.Owin")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_cookies(self):
        values = packages("Acme.Billing.Web/packages.config", "Microsoft.Owin.Security.Cookies")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.Cookies")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_host_systemweb(self):
        values = packages("Acme.Billing.Web/packages.config", "Microsoft.Owin.Host.SystemWeb")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Host.SystemWeb")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security(self):
        values = packages("Acme.Billing.Web/packages.config", "Microsoft.Owin.Security")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_facebook(self):
        values = packages("Acme.Billing.Web/packages.config", "Microsoft.Owin.Security.Facebook")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.Facebook")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_google(self):
        values = packages("Acme.Billing.Web/packages.config", "Microsoft.Owin.Security.Google")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.Google")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_microsoftaccount(self):
        values = packages("Acme.Billing.Web/packages.config", "Microsoft.Owin.Security.MicrosoftAccount")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.MicrosoftAccount")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_oauth(self):
        values = packages("Acme.Billing.Web/packages.config", "Microsoft.Owin.Security.OAuth")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.OAuth")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_twitter(self):
        values = packages("Acme.Billing.Web/packages.config", "Microsoft.Owin.Security.Twitter")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.Twitter")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_reference(self):
        values = references("Acme.Billing.Web/Acme.Billing.Web.csproj", "Microsoft.Owin")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_cookies_reference(self):
        values = references("Acme.Billing.Web/Acme.Billing.Web.csproj", "Microsoft.Owin.Security.Cookies")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.Cookies reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_host_systemweb_reference(self):
        values = references("Acme.Billing.Web/Acme.Billing.Web.csproj", "Microsoft.Owin.Host.SystemWeb")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Host.SystemWeb reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_reference(self):
        values = references("Acme.Billing.Web/Acme.Billing.Web.csproj", "Microsoft.Owin.Security")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_facebook_reference(self):
        values = references("Acme.Billing.Web/Acme.Billing.Web.csproj", "Microsoft.Owin.Security.Facebook")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.Facebook reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_google_reference(self):
        values = references("Acme.Billing.Web/Acme.Billing.Web.csproj", "Microsoft.Owin.Security.Google")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.Google reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_microsoftaccount_reference(self):
        values = references("Acme.Billing.Web/Acme.Billing.Web.csproj", "Microsoft.Owin.Security.MicrosoftAccount")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.MicrosoftAccount reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_oauth_reference(self):
        values = references("Acme.Billing.Web/Acme.Billing.Web.csproj", "Microsoft.Owin.Security.OAuth")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.OAuth reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_microsoft_owin_security_twitter_reference(self):
        values = references("Acme.Billing.Web/Acme.Billing.Web.csproj", "Microsoft.Owin.Security.Twitter")
        self.assertTrue(values, "Missing Acme.Billing.Web Microsoft.Owin.Security.Twitter reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.2"))

    def test_acme_billing_web_newtonsoft_json_reference(self):
        values = references("Acme.Billing.Web/Acme.Billing.Web.csproj", "Newtonsoft.Json")
        self.assertTrue(values, "Missing Acme.Billing.Web Newtonsoft.Json reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))



    def test_bundled_assets(self):
        web = ROOT / "Acme.Billing.Web"
        project = (web / "Acme.Billing.Web.csproj").read_text()
        for name, release in (("jquery-3.7.1", "3.7.1"), ("jquery.validate", "1.21.0")):
            for ext in (".js", ".min.js"):
                filename = name + ext
                self.assertIn("Scripts\\" + filename, project)
                header = (web / "Scripts" / filename).read_text(encoding="utf-8")[:160]
                self.assertIn("v" + release, header)
        self.assertFalse((web / "Scripts" / "jquery-1.10.2.js").exists())


if __name__ == "__main__":
    unittest.main()
