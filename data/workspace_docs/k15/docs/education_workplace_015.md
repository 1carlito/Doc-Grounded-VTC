# Campus Facilities Request Ledger

This reference file is maintained by the Education Workplace Operations group for facilities intake, after-hours access coordination, and room-level service routing. It is a static workspace artifact used by the facilities desk, building engineers, lab coordinators, and campus safety dispatchers when reconciling work orders against room schedules and contact directories.

The entries below reflect active and recently staged facilities records for instructional buildings. Ticket identifiers, room codes, requested service dates, access windows, and requester extensions are listed in the same format used by the internal facilities portal.

## Facilities Ticket Index

Facilities tickets use the pattern `SYSTEM-BLDG-AREA-NN`. The following HVAC-related records are associated with Building C and adjacent instructional zones.

| Ticket ID | System | Building Area | Status | Notes |
|---|---:|---|---|---|
| HVAC-BLDG-C-84 | HVAC | Building C | queued | Supply diffuser inspection |
| HVAC-BLDG-C-85 | HVAC | Building C | assigned | Thermostat calibration |
| HVAC-BLDG-C-86 | HVAC | Building C | staged | Return grille vibration |
| HVAC-BLDG-C-87 | HVAC | Building C | queued | Zone damper review |
| HVAC-BLDG-C-88 | HVAC | Building C | assigned | Airflow balance check |
| HVAC-BLDG-C-89 | HVAC | Building C | pending access | Ceiling cassette noise |
| HVAC-BLDG-C-90 | HVAC | Building C | staged | Condensate sensor review |
| HVAC-BLDG-C-91 | HVAC | Building C | pending access | Evening lab ventilation check |
| HVAC-BLDG-C-92 | HVAC | Building C | queued | Fan coil filter inspection |
| HVAC-BLDG-C-93 | HVAC | Building C | assigned | Occupancy schedule mismatch |
| HVAC-BLDG-C-94 | HVAC | Building C | staged | Supply temperature variance |
| HVAC-BLDG-C-95 | HVAC | Building C | queued | Pneumatic actuator review |
| HVAC-BLDG-C-96 | HVAC | Building C | assigned | Exhaust interlock test |
| HVAC-BLDG-C-97 | HVAC | Building C | pending access | Night setback override |
| HVAC-BLDG-C-98 | HVAC | Building C | staged | BAS trend verification |
| HVAC-BLDG-C-99 | HVAC | Building C | queued | Coil valve response check |

## Room and Lab Code Reference

Room codes are stored as product-style location codes in the facilities system. Lab rooms in Building 3C and nearby instructional wings are grouped together for routing because they share access controls, custodial coverage, and mechanical zones.

| Room Code | Room Type | Access Group | Primary Use |
|---|---|---|---|
| LAB-3A | Wet lab | Science evening | Intro biology |
| LAB-3B | Wet lab | Science evening | Chemistry prep |
| LAB-3C | Wet lab | Science evening | Environmental systems |
| LAB-3D | Wet lab | Science evening | Materials testing |
| LAB-3E | Dry lab | Science evening | Data acquisition |
| LAB-3F | Dry lab | Science evening | Robotics bench |
| LAB-3G | Wet lab | Science evening | Microbiology |
| LAB-3H | Dry lab | Science evening | Instrumentation |
| LAB-3J | Wet lab | Science evening | Anatomy models |
| LAB-3K | Dry lab | Science evening | CAD workstations |
| LAB-3L | Wet lab | Science evening | Water quality |
| LAB-3M | Dry lab | Science evening | Electronics |
| LAB-3N | Wet lab | Science evening | Soil analysis |
| LAB-3P | Dry lab | Science evening | Simulation |
| LAB-3Q | Wet lab | Science evening | Sample storage |
| LAB-3R | Dry lab | Science evening | Faculty project space |

## Requested Service Date Calendar

The facilities desk records requested dates in long-form month-day-year format for cross-system compatibility with the academic calendar. Dates below are used in the summer maintenance planning board for Building C instructional spaces.

| Requested Date | Calendar Block | Coverage Note |
|---|---|---|
| August 1, 2026 | Summer session | Limited custodial overlap |
| August 2, 2026 | Summer session | Weekend engineering coverage |
| August 3, 2026 | Summer session | Standard weekday coverage |
| August 4, 2026 | Summer session | Standard weekday coverage |
| August 5, 2026 | Summer session | Lab prep overlap |
| August 6, 2026 | Summer session | Evening access available |
| August 7, 2026 | Summer session | Reduced classroom occupancy |
| August 8, 2026 | Summer session | After-hours access block |
| August 9, 2026 | Summer session | Weekend engineering coverage |
| August 10, 2026 | Summer session | Standard weekday coverage |
| August 11, 2026 | Summer session | Standard weekday coverage |
| August 12, 2026 | Summer session | Lab prep overlap |
| August 13, 2026 | Summer session | Evening access available |
| August 14, 2026 | Summer session | Reduced classroom occupancy |
| August 15, 2026 | Summer session | Weekend engineering coverage |
| August 16, 2026 | Summer session | Weekend engineering coverage |

## Access Window Registry

Access windows are stored in Pacific Time and are used by campus safety, facilities technicians, and department coordinators. The following evening windows are valid for Building C lab access during summer maintenance.

| Access Window | Shift Band | Escort Requirement |
|---|---|---|
| 7:04-8:04 PM PT | Evening | Department escort optional |
| 7:19-8:19 PM PT | Evening | Department escort optional |
| 7:34-8:34 PM PT | Evening | Department escort optional |
| 7:49-8:49 PM PT | Evening | Department escort optional |
| 8:04-9:04 PM PT | Evening | Campus safety aware |
| 8:19-9:19 PM PT | Evening | Campus safety aware |
| 8:34-9:34 PM PT | Evening | Campus safety aware |
| 8:49-9:49 PM PT | Evening | Campus safety aware |
| 9:04-10:04 PM PT | Late evening | Escort recommended |
| 9:19-10:19 PM PT | Late evening | Escort recommended |
| 9:34-10:34 PM PT | Late evening | Escort recommended |
| 9:49-10:49 PM PT | Late evening | Escort recommended |
| 10:04-11:04 PM PT | Late evening | Escort required |
| 10:19-11:19 PM PT | Late evening | Escort required |
| 10:34-11:34 PM PT | Late evening | Escort required |
| 10:49-11:49 PM PT | Late evening | Escort required |

## Requester Extension Directory

Requester extensions are stored without punctuation and are mapped to department-facing contacts. The facilities portal accepts the `extNNNN` format for internal callbacks and ticket notifications.

| Extension | Department | Contact Role | Coverage |
|---|---|---|---|
| ext3796 | Science Division | Lab coordinator | Weekdays |
| ext3797 | Science Division | Prep room assistant | Weekdays |
| ext3798 | Science Division | Evening lab aide | Evenings |
| ext3799 | Science Division | Department technician | Weekdays |
| ext3800 | Science Division | Instructional support | Weekdays |
| ext3801 | Science Division | Safety liaison | Weekdays |
| ext3802 | Science Division | Stockroom coordinator | Weekdays |
| ext3803 | Science Division | Lab operations contact | Evenings |
| ext3804 | Science Division | Faculty support | Weekdays |
| ext3805 | Science Division | Equipment custodian | Weekdays |
| ext3806 | Science Division | Lab scheduler | Weekdays |
| ext3807 | Science Division | Program assistant | Weekdays |
| ext3808 | Science Division | Building coordinator | Weekdays |
| ext3809 | Science Division | Department chair office | Weekdays |
| ext3810 | Science Division | Evening supervisor | Evenings |
| ext3811 | Science Division | Safety cabinet custodian | Weekdays |

## Intake Record Shape

Facilities intake records are exported as Markdown tables and CSV rows with the same field order. The canonical field order is:

```text
facilities_ticket,room_code,requested_date,access_window,requester_extension,system,status,notes
```

Example row format:

```csv
HVAC-BLDG-C-91,LAB-3C,"August 8, 2026","8:49-9:49 PM PT",ext3803,HVAC,pending access,"Evening lab ventilation check"
```

## Routing Notes

- HVAC tickets for Building C are routed to the mechanical services queue before campus safety receives the access window.
- Lab room codes beginning with `LAB-3` require confirmation that instructional materials are secured before after-hours entry is logged.
- Requested dates in August 2026 are reconciled against summer session occupancy and custodial staffing.
- Evening access windows after 9:00 PM PT may require an escort depending on the room type and active building schedule.
- Requester extensions in the Science Division directory are used for callback attempts, ticket comments, and closure notifications.

## Archive Policy

Completed facilities records remain in the active ledger for one academic term. After the term closes, ticket identifiers, room codes, requested dates, access windows, and requester extensions are retained in the facilities archive for audit and trend analysis. The archive preserves exact field values so that historical work orders can be matched against building automation logs, access-control events, and department communications.
