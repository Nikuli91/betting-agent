"""Asetukset ja polut."""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(os.environ.get("BAGENT_ROOT", Path(__file__).resolve().parents[2]))
CONFIG_PATH = ROOT / "config" / "settings.yaml"
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
# Kokeilusarjat (BAGENT_LEAGUE_SET=experiment): oma tietokanta, jotta paperiajon data ja Elo eivät muutu.
EXPERIMENT = os.environ.get("BAGENT_LEAGUE_SET") == "experiment"
DB_PATH = DATA_DIR / ("bagent_experiment.duckdb" if EXPERIMENT else "bagent.duckdb")


@lru_cache(maxsize=1)
def settings() -> dict[str, Any]:
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    if EXPERIMENT:  # paperiajo ja kerroinsnapshot eivät koskaan aseta tätä
        cfg["leagues"] = {**cfg["leagues"], **cfg.get("experiment_leagues", {})}
    return cfg


def secret(name: str) -> str | None:
    """Salaisuus ympäristömuuttujasta tai .env-tiedostosta. Arvoa ei koskaan tulosteta."""
    val = os.environ.get(name)
    if val:
        return val.strip()
    env = ROOT / ".env"
    if env.exists():
        from dotenv import dotenv_values
        val = dotenv_values(env).get(name)
    return val.strip() if val else None


def season_code(start_year: int) -> str:
    """2020 -> '2021' (football-data.co.uk:n kausikoodi kaudelle 2020/21)."""
    return f"{start_year % 100:02d}{(start_year + 1) % 100:02d}"


def season_label(start_year: int) -> str:
    return f"{start_year}/{(start_year + 1) % 100:02d}"


def main_leagues() -> list[str]:
    """Analysoitavat sarjat (ei Elo-syöttösarjoja)."""
    return list(settings()["leagues"])


def leagues_sql(leagues: list[str] | None = None) -> str:
    return ", ".join(f"'{lg}'" for lg in (leagues or main_leagues()))


def league_pool(label: str) -> str:
    """Elo-pooli sarjatunnukselle; '<SARJA>_FEEDER' kuuluu sarjansa pooliin."""
    return settings()["leagues"][label.removesuffix("_FEEDER")]["pool"]


def league_tier(label: str) -> int:
    lc = settings()["leagues"][label.removesuffix("_FEEDER")]
    return lc["tier"] + (1 if label.endswith("_FEEDER") else 0)
