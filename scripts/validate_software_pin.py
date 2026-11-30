"""Tarkista instanssin ohjelmistorevision ja käynnistysviittausten eheys.

Skripti vertaa config/software.json-tiedoston kanonista ohjelmistorevisiota
instanssin GitHub Actions -työnkulun uses-viittaukseen ja workflow_call-syötteeseen.
Se ei hae tai muuta GitHub-asetuksia eikä kirjoita tiedostoja.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EXPECTED_REPOSITORY = "mikknikk/aiheseurain"
EXPECTED_WORKFLOW = ".github/workflows/instance-start.yml"
SHA_PATTERN = re.compile(r"^[0-9a-f]{40}$")


def validate_software_pin(config: object, workflow_text: str) -> list[str]:
    """Palauta kaikki ohjelmistokiinnityksen rakenteelliset ristiriidat."""
    errors: list[str] = []

    if not isinstance(config, dict):
        return ["config/software.json: juuren on oltava JSON-objekti."]

    required = {
        "schema_version",
        "software_repository",
        "software_revision",
        "update_policy",
    }
    missing = required - set(config)
    unknown = set(config) - required
    if missing:
        errors.append(
            "config/software.json: puuttuvat kentät: "
            + ", ".join(sorted(missing))
        )
    if unknown:
        errors.append(
            "config/software.json: tuntemattomat kentät: "
            + ", ".join(sorted(unknown))
        )

    if config.get("schema_version") != "1.0.0":
        errors.append("schema_version: odotetaan arvoa 1.0.0.")

    if config.get("software_repository") != EXPECTED_REPOSITORY:
        errors.append(
            f"software_repository: arvon on oltava {EXPECTED_REPOSITORY}."
        )

    revision = config.get("software_revision")
    if not isinstance(revision, str) or not SHA_PATTERN.fullmatch(revision):
        errors.append(
            "software_revision: arvon on oltava täsmälleen 40 pientä "
            "heksadesimaalimerkkiä sisältävä commit-SHA."
        )

    if config.get("update_policy") != "manual":
        errors.append("update_policy: ensimmäisessä versiossa sallitaan vain manual.")

    # Etsi vain GitHub Actionsin uses-rivit. Muiden actionien viitteet eivät
    # kuulu ohjelmistorevision vertailuun.
    uses_values = re.findall(r"(?m)^\s*uses:\s*([^\s]+)\s*$", workflow_text)
    expected_prefix = f"{EXPECTED_REPOSITORY}/"
    software_uses = [
        value for value in uses_values if value.startswith(expected_prefix)
    ]

    if len(software_uses) != 1:
        errors.append(
            "Käynnistystyönkulussa on oltava täsmälleen yksi viittaus "
            "odotettuun Aiheseurain-ohjelmistorepoon."
        )
    elif isinstance(revision, str) and SHA_PATTERN.fullmatch(revision):
        expected_uses = f"{EXPECTED_REPOSITORY}/{EXPECTED_WORKFLOW}@{revision}"
        if software_uses[0] != expected_uses:
            errors.append(
                "Käynnistystyönkulun uses-viittauksen repositorio, polku "
                "tai SHA ei vastaa config/software.json-tiedostoa."
            )

    input_values = re.findall(
        r"(?m)^\s*software_revision:\s*([^\s#]+)\s*$", workflow_text
    )
    if len(input_values) != 1:
        errors.append(
            "Käynnistystyönkulussa on oltava täsmälleen yksi "
            "software_revision-syöte."
        )
    elif isinstance(revision, str) and SHA_PATTERN.fullmatch(revision):
        if input_values[0] != revision:
            errors.append(
                "workflow_callin software_revision-syöte ei vastaa "
                "config/software.json-tiedoston SHA:ta."
            )

    return errors


def main() -> int:
    """Lue määritykset, suorita vertailu ja palauta CI:lle sopiva poistumiskoodi."""
    parser = argparse.ArgumentParser(
        description="Tarkista instanssin ohjelmistorevision SHA-kiinnitys."
    )
    parser.add_argument(
        "--software-config",
        type=Path,
        default=Path("config/software.json"),
        help="Ohjelmistorevision kanoninen JSON-määritys.",
    )
    parser.add_argument(
        "--workflow",
        type=Path,
        default=Path(".github/workflows/start-instance.yml"),
        help="Instanssin käynnistystyönkulku.",
    )
    args = parser.parse_args()

    try:
        config = json.loads(args.software_config.read_text(encoding="utf-8"))
        workflow_text = args.workflow.read_text(encoding="utf-8")
    except OSError as error:
        print(f"Virhe tiedoston lukemisessa: {error}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as error:
        print(
            f"Virheellinen JSON tiedostossa {args.software_config}, "
            f"rivi {error.lineno}, sarake {error.colno}: {error.msg}",
            file=sys.stderr,
        )
        return 1

    errors = validate_software_pin(config, workflow_text)
    if errors:
        for error in errors:
            print(f"Virhe: {error}", file=sys.stderr)
        return 1

    print("Ohjelmistorevision määritys ja käynnistysviittaukset täsmäävät.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
