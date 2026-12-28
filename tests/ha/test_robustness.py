"""Regression tests: concurrency, vehicles that change, issues that end."""

from __future__ import annotations

import asyncio
from dataclasses import replace
from unittest.mock import patch

from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import entity_registry as er, issue_registry as ir
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.leapmotor_cloud.api import DEMO_PIN, DEMO_VIN
from custom_components.leapmotor_cloud.const import DOMAIN


async def test_parallel_charge_plan_changes_are_all_kept(
    hass: HomeAssistant, demo_entry: MockConfigEntry
) -> None:
    coordinator = demo_entry.runtime_data
    coordinator.client.command_delay = 0.05
    await asyncio.gather(
        coordinator.async_set_charge_plan(DEMO_VIN, limit=70),
        coordinator.async_set_charge_plan(DEMO_VIN, start="23:15"),
        coordinator.async_set_charge_plan(DEMO_VIN, enabled=True),
    )
    plan = await coordinator.client.get_charge_plan(coordinator.vehicles[DEMO_VIN])
    assert (plan["percent"], plan["beginTime"], plan["isEnable"]) == (70, "23:15", 1)


async def test_vehicle_added_later_gets_all_entities(
    hass: HomeAssistant, demo_entry: MockConfigEntry
) -> None:
    coordinator = demo_entry.runtime_data
    client = coordinator.client
    second = replace(client._vehicle, vin="LDEMO000000000002", nickname="Second")
    coordinator._vehicles_fetched = 0.0
    with patch.object(client, "get_vehicles", return_value=[client._vehicle, second]):
        await coordinator.async_refresh()
        await hass.async_block_till_done()
    registry = er.async_get(hass)

    def keys(vin: str) -> set[str]:
        return {
            f"{entry.domain}.{entry.unique_id.removeprefix(vin)}"
            for entry in er.async_entries_for_config_entry(registry, demo_entry.entry_id)
            if entry.unique_id.startswith(vin)
        }

    assert keys(second.vin) == keys(DEMO_VIN) - {"select._demo_scenario"}


async def test_certificate_issue_ends_when_the_server_is_verified_again(
    hass: HomeAssistant, demo_entry: MockConfigEntry
) -> None:
    coordinator = demo_entry.runtime_data
    issue_id = f"server_certificate_changed_{demo_entry.entry_id}"
    coordinator._create_issue("server_certificate_changed", severity=ir.IssueSeverity.ERROR)
    assert ir.async_get(hass).async_get_issue(DOMAIN, issue_id) is not None
    await coordinator.async_refresh()
    assert ir.async_get(hass).async_get_issue(DOMAIN, issue_id) is None


async def test_confirming_the_same_pin_unblocks_commands(
    hass: HomeAssistant, demo_entry: MockConfigEntry
) -> None:
    coordinator = demo_entry.runtime_data
    coordinator.pin_rejected.add(DEMO_VIN)
    coordinator._create_issue(
        "pin_rejected", severity=ir.IssueSeverity.ERROR, suffix=DEMO_VIN, placeholders={}
    )
    flow = await hass.config_entries.options.async_init(demo_entry.entry_id)
    flow = await hass.config_entries.options.async_configure(
        flow["flow_id"], {"next_step_id": "pins"}
    )
    flow = await hass.config_entries.options.async_configure(flow["flow_id"], {"pin": DEMO_PIN})
    assert flow["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    assert DEMO_VIN not in demo_entry.runtime_data.pin_rejected
    assert ir.async_get(hass).async_get_issue(DOMAIN, f"pin_rejected_{DEMO_VIN}") is None


async def test_removing_the_account_removes_the_pin_issue(
    hass: HomeAssistant, demo_entry: MockConfigEntry
) -> None:
    demo_entry.runtime_data._create_issue(
        "pin_rejected", severity=ir.IssueSeverity.ERROR, suffix=DEMO_VIN, placeholders={}
    )
    await hass.config_entries.async_remove(demo_entry.entry_id)
    assert ir.async_get(hass).async_get_issue(DOMAIN, f"pin_rejected_{DEMO_VIN}") is None
