# Changelog

## 1.1.0

Changes from the review for the HACS default list:

- The raw command action `send_command` is only available to administrators.
- Charging schedule: when a part that is not being changed (enabled, start, end, days,
  circulation, recharge) cannot be read, nothing is sent instead of filling it in with defaults.
- Air conditioning: changing temperature, fan level or mode keeps recirculation and the other
  settings the vehicle reports. While it runs, an unknown setting is not replaced by a guess.
- Server certificate: a new certificate is never trusted automatically, also not a regular
  renewal; the repair dialog shows its fingerprint. Signing in again and reconfiguring check the
  pinned certificate and ask before the password is sent. The security option *strict* is gone
  because the default now confirms every change; entries that use it keep working.
- README: installing through the HACS search comes first.

## 1.0.1

- Brand images (icon and logo, light and dark) ship with the integration in `brand/`, so
  Home Assistant and the Marketplace show them without the brands repository.
- Manifest: `categories` and `connectivity` for the Marketplace filters.
- CI: the HACS check runs without ignored checks.

## 1.0.0

First release.

- Asynchronous client for the Leapmotor international cloud with stored and refreshed
  sessions, login budget, request pacing and certificate pinning.
- Sensors, binary sensors, lock, climate, covers (windows, sunshade, tailgate), switches,
  numbers, selects, time entities, buttons, device tracker, vehicle picture and software update.
- Vehicle PIN stored per vehicle and used automatically; a rejected PIN is never repeated.
- Adaptive polling, optional wallbox power trigger, daily request limit and error back-off.
- Actions for climate, charging schedule, climate timers, vehicle preparation, destinations and
  raw commands.
- Animated dashboard cards and a dashboard strategy.
- Real vehicle pictures: the app's picture package (model and colour of the car) is downloaded
  once, stored locally and stacked by the vehicle and status cards (doors, tailgate, windows,
  charging animation); option `image` for an own picture.
- Simulated vehicle for trying everything without an account.
- Repairs for a changed server certificate, a rejected PIN, a rejected app certificate and
  session conflicts; redacted diagnostics.
- Blueprint for charging with solar surplus.
