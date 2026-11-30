# Track-day catalogue expansion — 30 November 2026

Added TrackAddict, RaceCapture App, RaceCapture/Track MK4, Garmin Catalyst 2, Harry's LapTimer Petrolhead, RaceBox Micro, Lap Legend and TrackLink. Research: workspace/results/track-day-research.md; image sources: apps/web/IMAGE_SOURCES.md. Provider and app-store claims; product operation not independently tested.

/root/frontend reports typecheck and build passed after final change. /root confirmed 16 entries and searched TrackLink in the browser; detail displayed account and GPS requirements. /root/qa inspected the eight images and selected source claims, found missing Garmin acceleration filtering and road-use description; /root/frontend corrected it using Garmin source, then reran typecheck and build. The final correction has not been independently re-reviewed. Image reuse rights and comprehensive responsive/accessibility checks remain unverified. No release gate passed.

Final hashes, uncommitted:
- apps/web/lib/catalogue.ts: 4c2f154b1e787ce6670b6517fa6e186f6314259ad441b6b3061c4839df133295
- apps/web/IMAGE_SOURCES.md: e72448f95609150ef861bfeeeca277b38c2880f51a5c685f454388aaf861d66d
