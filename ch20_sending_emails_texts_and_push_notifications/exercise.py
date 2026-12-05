"""
Chapter 20: Sending Emails, Texts, and Push Notifications
Section: EZGmail Dry Runs, SMS Gateways & ntfy Push Alerts
Exercise: Format SMS gateway addresses and route alerts by severity level.
"""

import re


def to_sms_gateway(phone: str, domain: str) -> str:
    digits = "".join(re.findall(r"\d", phone))
    return f"{digits}@{domain}"


def route_alert(severity: str) -> list[str]:
    if severity.lower() == "critical":
        return ["email", "push"]
    return ["push"]


def run_exercise() -> None:
    print("Gateway:", to_sms_gateway("212-555-1234", "vtext.com"), "| Critical route:", route_alert("critical"))


if __name__ == "__main__":
    run_exercise()
