"""Temporär: zeigt, was der Test-Speicher wirklich enthält."""

from homeassistant.helpers.storage import Store


async def test_zz_debug(hass, hass_storage):
    await Store(hass, 1, "enhanced_notify").async_save({"items": [{"id": "x"}]})
    raw = dict(hass_storage)
    loaded = await Store(hass, 1, "enhanced_notify").async_load()
    import homeassistant.const as c
    import pytest_homeassistant_custom_component as p
    assert False, f"HA={c.__version__} plugin={getattr(p, '__version__', '?')} raw={raw!r} loaded={loaded!r}"
