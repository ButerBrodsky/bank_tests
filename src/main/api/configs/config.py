from pathlib import Path
from typing import Any


class Config:
    _instance = None
    _dictionary: dict[str, Any] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)
            cls._find_property()
        return cls._instance

    @classmethod
    def _find_property(cls) -> None:
        config_path = Path(__file__).parents[4] / "resources" / "urls.properties"

        if not config_path.exists():
            raise FileNotFoundError(f"Config path not found: {config_path}")

        with open(config_path, "r") as f:
            for line in f:
                if "=" in line:
                    key, value = line.split("=", 1)
                    cls._dictionary[key.strip()] = value.strip()

    @property
    def backend_url(self) -> str | None:
        return self._dictionary.get("backendUrl")

    @property
    def db_url(self) -> str | None:
        return self._dictionary.get("dataBaseUrl")
