"""Small, dependency-free catalog for D-Bus display names and enum text.

Only presentation strings are translated. Protocol identifiers, numeric values,
configuration names and diagnostics remain stable across languages. Language is
selected explicitly in configuration, never from the host process's locale.
"""

DEFAULT_LANGUAGE = "en"

TANK_NAME = "tank.name"
TANK_CUSTOM_NAME = "tank.custom_name"
PUMP_NAME = "pump.name"
VALVE_NAME = "valve.name"
TANK_STATUS_OK = "tank.status.ok"
TANK_STATUS_UNKNOWN_SENSOR = "tank.status.unknown_sensor"
VALVE_OPEN = "valve.open"
VALVE_CLOSED = "valve.closed"
MODE_AUTO = "mode.auto"

CATALOGS: dict[str, dict[str, str]] = {
    "en": {
        TANK_NAME: "Water tank",
        TANK_CUSTOM_NAME: "Water tank (HA)",
        PUMP_NAME: "Water pump",
        VALVE_NAME: "City water valve",
        "connected": "Connected",
        "disconnected": "Disconnected",
        "unknown": "Unknown",
        TANK_STATUS_OK: "OK",
        TANK_STATUS_UNKNOWN_SENSOR: "Unknown sensor",
        "on": "On",
        "off": "Off",
        VALVE_OPEN: "Open",
        VALVE_CLOSED: "Closed",
        MODE_AUTO: "Automatic",
    },
    "ru": {
        TANK_NAME: "Бак для воды",
        TANK_CUSTOM_NAME: "Бак для воды (HA)",
        PUMP_NAME: "Водяной насос",
        VALVE_NAME: "Клапан городской воды",
        "connected": "Подключено",
        "disconnected": "Отключено",
        "unknown": "Неизвестно",
        TANK_STATUS_OK: "Норма",
        TANK_STATUS_UNKNOWN_SENSOR: "Нет данных датчика",
        "on": "Включено",
        "off": "Выключено",
        VALVE_OPEN: "Открыт",
        VALVE_CLOSED: "Закрыт",
        MODE_AUTO: "Автоматически",
    },
    "de": {
        TANK_NAME: "Wassertank",
        TANK_CUSTOM_NAME: "Wassertank (HA)",
        PUMP_NAME: "Wasserpumpe",
        VALVE_NAME: "Stadtwasserventil",
        "connected": "Verbunden",
        "disconnected": "Getrennt",
        "unknown": "Unbekannt",
        TANK_STATUS_OK: "OK",
        TANK_STATUS_UNKNOWN_SENSOR: "Keine Sensordaten",
        "on": "Ein",
        "off": "Aus",
        VALVE_OPEN: "Offen",
        VALVE_CLOSED: "Geschlossen",
        MODE_AUTO: "Automatisch",
    },
    "nl": {
        TANK_NAME: "Watertank",
        TANK_CUSTOM_NAME: "Watertank (HA)",
        PUMP_NAME: "Waterpomp",
        VALVE_NAME: "Leidingwaterklep",
        "connected": "Verbonden",
        "disconnected": "Niet verbonden",
        "unknown": "Onbekend",
        TANK_STATUS_OK: "OK",
        TANK_STATUS_UNKNOWN_SENSOR: "Geen sensorgegevens",
        "on": "Aan",
        "off": "Uit",
        VALVE_OPEN: "Open",
        VALVE_CLOSED: "Gesloten",
        MODE_AUTO: "Automatisch",
    },
}

SUPPORTED_LANGUAGES = tuple(CATALOGS)


def normalize_language(language: str | None) -> str:
    """Accept locale variants such as ``ru-RU`` or ``de_DE.UTF-8@euro``.

    Unsupported, empty or non-string configuration values use English. This is
    intentionally independent of LANG/LC_ALL and the OS's installed locales.
    """
    if not isinstance(language, str):
        return DEFAULT_LANGUAGE
    base = language.strip().lower().replace("_", "-")
    base = base.split(".", 1)[0].split("@", 1)[0].split("-", 1)[0]
    return base if base in CATALOGS else DEFAULT_LANGUAGE


def translate(message_id: str, language: str | None = DEFAULT_LANGUAGE) -> str:
    """Resolve a message, falling back to English and then its stable key."""
    catalog = CATALOGS[normalize_language(language)]
    return catalog.get(message_id, CATALOGS[DEFAULT_LANGUAGE].get(message_id, message_id))
