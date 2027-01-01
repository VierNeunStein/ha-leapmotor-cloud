# Changelog

## Unreleased

- Security: the actions that control the vehicle (climate, charging schedule, climate schedule, prepare car, send
  destination) now need the right to control its entities. Before, a user with read-only access could call them.
  Automations and administrators are not affected.
- Security: redirects of the server are not followed, so the token and the password cannot be passed on to another
  address.
- Diagnostics: the vehicle identification number and the user name are also removed inside texts such as error
  messages.
- A message such as "the vehicle is locked" is no longer taken for a locked account.

## 1.2.2

- An internet or cloud outage no longer discards the session and no longer uses up the limited number of
  logins; before, data could stay away for hours after a short outage. The limit now also holds when Home Assistant
  repeats a failed setup.
- An error page of the server during the PIN check is no longer taken for a wrong PIN.
- Confirming the same PIN again in the options unblocks the commands.
- Charge limit, schedule and times changed at the same moment no longer overwrite each other.
- A vehicle that is added to the account later gets all its entities without a restart.
- The repair notice about a changed server certificate ends when the known certificate is back; notices
  about a rejected PIN end when the account is removed.
- Signing in again takes one login instead of two.
- Unexpected answers of the cloud and damaged picture packages no longer interrupt an update.
- Diagnostics: more identifiers are removed.
- Demo vehicle: recirculation and seat settings of the quick climate commands are simulated.

## 1.2.1

- App design: on narrow phones the windscreen button, the average consumption and the vehicle status fit their
  tiles.
- Both designs: on narrow phones the list of the status card is no longer cut off when the car is shown as a
  drawing.
- README: screenshots of both designs.

## 1.2.0

- Two designs to choose from: the animated cards as before (`animated`, still the default) and
  a light one modelled on the Leapmotor app (`app`), with its start page, charging centre and
  temperature control. The option `design` can be set for the whole dashboard or per card.
- The dashboard strategy has a visual editor (*Edit dashboard*): design, wallbox and solar
  sensor, and the vehicle picture can be set without YAML.
- Climate card: a temperature that was just set is still sent when you leave the dashboard right
  after it.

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
