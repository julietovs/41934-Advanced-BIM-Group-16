# Changelog

## 2026-12-01

- Updated the A4 runner to register `indoor_climate` and removed its references to the previous ventilation checker.
- Added `analyse(model)` to read available temperature, occupancy and supply airflow values from `IfcSpace` and report them in `result.json`.
- Added an example JSON result and a test using a synthetic IFC. The test verifies that zero is preserved and missing values are reported as `null`.
- Updated the README with instructions for the runner and retained the A3 Bonsai workflow for CSV export, import and verification. IDS is documented as an optional check for property presence.

## 2026-11-25

- Added the Bonsai CSV import and pre/post-import export scripts to A4.
- Updated the tutorial to verify the saved IFC by rerunning Code 1.

## 2026-11-23

- Adapted Tim McGinley's Week 11 IFC starter (commit `08c3af9`) for Building #2601 ventilation use case.
- Added a room-level airflow comparison, JSON and CSV output, an IFC field inventory, and IDS generation for the confirmed scope.
