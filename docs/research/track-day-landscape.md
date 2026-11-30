# Track-day GPS, lap timing and telemetry landscape

Research date: 30 November 2026. Scope: recreational circuit users evaluating lap timing, data logging, video and driving analysis. Geography is not fixed; availability, pricing, plans and exact compatibility vary by region and model. Product attributes below are manufacturer or developer claims, not hands-on tests or endorsements. Image reuse rights are not established. No customer interviews or independent performance testing have been performed.

## Decision framework

Start with the activity: live lap/sector feedback, reviewing lines and speed after a session, syncing data to video, or capturing car signals such as throttle and RPM. Then check (1) phone-only versus dedicated hardware; (2) sampling rate of the exact GPS unit; (3) standalone recording and battery/power; (4) vehicle sensor and camera compatibility; (5) app platform and file export; (6) cost of hardware, app, subscriptions and accessories; and (7) track availability. Sampling rate alone does not establish timing accuracy; compare placement, satellite visibility, processing, timing line definition and independent tests. A feature that uses GPS does not necessarily provide ECU data. Avoid use on public roads.

## Dedicated devices and receivers

| Product | What the provider describes | Setup and caveats | Primary evidence |
|---|---|---|---|
| RaceBox Mini | 25 Hz phone-connected GNSS receiver | Pair with supported app; check exact app compatibility. | [RaceBox](https://www.racebox.pro/products/racebox-mini) |
| RaceBox Mini S | 25 Hz receiver with onboard recording | Standalone recording differs from Mini; verify app and mounting. | [RaceBox](https://www.racebox.pro/products/racebox-mini-s) |
| RaceBox Micro | Compact GNSS board with onboard storage | DIY module requires external power; verify current specifications. | [RaceBox](https://www.racebox.pro/products/racebox-micro) |
| dragy Pro | GPS performance meter with memory and IMU, up to 25 Hz | Use compatible app; dragy Lap's supported models must be checked individually. | [dragy](https://app.godragy.com/) |
| Garmin Catalyst 2 | In-car track coaching, session review and drag timing | Dedicated unit and ecosystem; intended for recreational circuit use, not public roads. | [Garmin](https://www.garmin.com/en-US/newsroom/press-release/automotive/optimize-time-on-the-track-with-the-cutting-edge-garmin-catalyst-2/) |
| AiM Solo 2 | Dedicated GPS lap timer and data logger | Provider cites 25 Hz GNSS; check region, stock and analysis setup. | [AiM](https://store.aim-sportline.com/en/lap-timers/23-solo-2.html) |
| AiM Solo 2 DL | GPS lap timer/logger with ECU connections | ECU compatibility and cable depend on vehicle; distinguish from Solo 2. | [AiM](https://store.aim-sportline.com/en/lap-timers/37-86-solo-2-dl.html) |
| Qstarz LT-9000S | Standalone 25 Hz racing logger with display | Provider describes track and drag modes; regional availability unverified. | [Qstarz](https://racing.qstarz.com/Products/LT-9000S.html) |
| Qstarz BL-1000GT | 10 Hz Bluetooth GNSS logger with microSD | Check app pairing and account requirements. | [Qstarz](https://racing.qstarz.com/Products/BL-1000GT.html), [FAQ](https://racing.qstarz.com/Products/FAQ_BL-1000GT.html) |
| Qstarz BL-818GT | 10 Hz Bluetooth GPS receiver | Different model from BL-1000GT; app and phone required for app workflows. | [Qstarz](https://racing.qstarz.com/Products/BL-818GT.html) |
| Dual XGPS160 | 10 Hz Bluetooth GNSS receiver | Requires a compatible app for lap timing; check device compatibility. | [Dual](https://www.dualav.com/product/gps-solutions/gps/xgps160-skypro-gps-receiver/) |
| VBOX LapTimer | Predictive display and GNSS lap logger | Confirm exact model, configuration and stock. | [Racelogic](https://www.vboxmotorsport.co.uk/en/vbox-laptimer) |
| Performance Box Touch | Touchscreen GPS performance and lap timer | 10 Hz according to provider documentation; power and accessories vary. | [Racelogic](https://developers.racelogic.co.uk/Portal/About/hardware.html), [manual](https://support-centre.racelogic.co.uk/motorsport/performance-meters/pbt/ug/user-interface/) |
| VBOX Sport | Compact GNSS logger and compatible iOS workflows | Legacy status and conflicting 20/25 Hz descriptions require version-specific confirmation; no single rate asserted. | [VBOX](https://www.vboxmotorsport.co.uk/en/vbox-sport/), [older manual](https://www.vboxmotorsport.co.uk/downloads/manuals/VBOX%20Sport%20Manual.pdf) |
| RaceCapture/Track MK4 | GPS and vehicle telemetry logger with predictive lap timing | Vehicle signals need compatible connection, setup and equipment. | [Autosport Labs](https://www.autosportlabs.com/product/racecapture-track-real-time-motorsports-telemetry-system/) |

## Lap timing and track-day apps

| App | Provider-reported role | Platform/setup cautions | Primary evidence |
|---|---|---|---|
| RaceChrono | Lap/sector timing and data analysis; Pro adds video features | Phone GPS or supported external receiver; edition/platform features differ. | [RaceChrono](https://racechrono.com/) |
| dragy Lap | Predictive lap timing, lap comparison and video | Requires a compatible dragy receiver. | [Google Play](https://play.google.com/store/apps/details?id=com.dragylap) |
| RaceBox app | Companion to RaceBox devices for track and drag sessions | Device companion; check specific compatible model. | [RaceBox](https://www.racebox.pro/products/mobile-app) |
| TrackAddict | GPS lap timing, sectors, comparison and video | Phone GPS, optional compatible external GPS or OBD hardware. | [Google Play](https://play.google.com/store/apps/details?id=com.hptuners.trackaddict), [App Store](https://apps.apple.com/us/app/trackaddict/id632355692) |
| Harry's LapTimer Petrolhead | Lap timing and analysis with video | Edition and platform determine features; confirm accessories. | [Harry's](https://www.gps-laptimer.de/products) |
| Lap Legend | Predictive lap timing, video and analysis | Android listing; confirm hardware support and regional availability. | [Google Play](https://play.google.com/store/apps/details?id=com.dauntlessdevices.laplegend) |
| TrackLink | GPS lap timing, session maps and comparisons | Android listing; DriverLink account required; external GPS optional. | [Google Play](https://play.google.com/store/apps/details?id=com.tracklinkmobile) |
| VRacer | Lap and sector timing with predictive and telemetry options | Android/iOS; phone GPS or supported external receiver; hardware needed for extra telemetry. | [Google Play](https://play.google.com/store/apps/details?id=io.velocitysoft.vracer), [App Store](https://apps.apple.com/us/app/vracer-gps-track-day-lap-timer/id6756029509) |
| Track Attack! | Lap timing, delta and video | iOS, phone GPS or supported RaceBox; check compatibility. | [App Store](https://apps.apple.com/us/app/track-attack-lap-timer-maps/id1557802135) |
| Lapster Racing | GPS lap and sector timing | iOS, phone GPS or listed RaceBox; confirm supported devices. | [App Store](https://apps.apple.com/us/app/lapster-racing-gps-lap-timer/id6760749800) |
| LapTracker.app | GPS lap and sector timing | iOS, phone GPS or listed RaceBox; confirm supported devices. | [App Store](https://apps.apple.com/us/app/laptracker-app/id1563975707) |
| 130R | Lap/sector timing and CSV export | Android phone GPS; developer says no account. | [Google Play](https://play.google.com/store/apps/details?id=com.psardaro.x130r) |
| APEX Pro (New) | GPS lap timing with optional advanced hardware | iOS; advanced and subscription-dependent features vary. | [App Store](https://apps.apple.com/us/app/apex-pro-new/id1622912479) |
| Trackside | Lap comparison and video | iOS; specific RaceBox/dragy receivers and optional OBD support need model confirmation. | [App Store](https://apps.apple.com/us/app/trackside-gps-lap-timer/id6796196239) |
| Porsche Track Precision | Vehicle-connected driving analysis | Specific Porsche models and equipment required; not a universal car app. | [App Store](https://apps.apple.com/us/app/porsche-track-precision/id906372410) |
| GridLine | Phone GPS and imported telemetry analysis | Android; check formats and regional availability. | [Google Play](https://play.google.com/store/apps/details?id=com.tractionlabs.gridline) |

## Telemetry and analysis ecosystems

- [AiM RaceStudio 3 Analysis](https://www.aim-sportline.com/docs/racestudio3/manual/html/analysis.html) analyses supported AiM session data, overlays laps and channels, and can link video. It is distinct from the Solo 2 DL hardware.
- [VBOX Video HD2](https://vboxmotorsport.co.uk/en/vbox-video-hd2-built-for-motorsport) combines video with GNSS and supported integrations; [Circuit Tools](https://vboxmotorsport.co.uk/software/) is analysis software whose supported files vary by platform. [HD1](https://support-centre.racelogic.co.uk/motorsport/video-data-loggers/vbhd1/overview/) is a different single-camera product.
- [MoTeC i2](https://www.motec.com.au/products/I2) analyses logged data; i2 Standard is described for MoTeC logger or ECU data. Pro capabilities and access differ; do not assume arbitrary file compatibility.
- [RaceCapture App](https://wiki.autosportlabs.com/RaceCapture_App_User%27s_Guide) and Podium are part of Autosport Labs' ecosystem. Direct Wi-Fi telemetry depends on supported hardware, firmware, connectivity and setup; see the [firmware announcement](https://www.autosportlabs.com/new-2-25-0-firmware-direct-wifi-telemetry-to-podium-100-hz-lap-timing-and-more/).
- [Garmin Catalyst app](https://www8.garmin.com/manuals/webhelp/GUID-9592B201-210B-4F3A-9081-7F876CC81A25/EN-US/GUID-79B95DF4-E4A6-4F03-8ADA-479A97C99864.html) is a companion for reviewing Catalyst 2 sessions, not a substitute for the hardware.
- [Race Technology DL1 FD](https://server.race-technology.com/us/racing/data-logging/dl1-fd) is a dedicated logger; power, GPS antenna and analysis software need consideration. [AiM SmartyCam 3](https://aim-sportline.com/download/doc/eng/smartycam_3/SmartyCam3_eng.pdf) is a video system with configuration-dependent GPS/logger options.

## Evidence gaps and next checks

Vendor copy does not establish accuracy, ease of use, customer satisfaction, warranty, stock, current total price or universal compatibility. Check primary sources for specific phone OS versions, receiver model, subscription, mounting, power, exports, lap delta and video support before publication. Verify image usage rights and all product assets before public release. Interview track-day drivers and instructors and test comparison tasks; no demand, ranking or winner is established by this desk research.
