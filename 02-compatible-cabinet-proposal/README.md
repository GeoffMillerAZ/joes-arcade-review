# Compatible cabinet proposal

Open **index.html** for the offline 3D review. Use the companion **review-drawings PDF** to view or print the dimensioned copies. Tables and static views are available with scripting or graphics disabled.

This arcade cabinet is an automated mockup for Joe's review. We can make any modifications needed. The STEP assembly contains named plywood cores and the unchanged panel at Z=37.750 in (player face). The two DXFs are inch sheet layouts. CUT_CORE and CUT_THRU identify candidate geometry. REVIEW_HOLD keeps the side profile corner and screen frame parts visible for fit review. REVIEW_SHEET and REVIEW_LABELS are annotations. Confirm the side corner cleanup, hardware, banded joints and monitor before CAM.

## Mounting and optional cutouts

**Underside control mounting holes and recesses are not included.** The control panel includes the 29 through-openings for buttons, joysticks, trackball and cup holders. Its joystick and trackball mounting marks are reference diagrams only. Underside screw/pilot holes, threaded-insert holes, countersinks, counterbores and hardware recesses are not cut into the control panel.

We can add suitable mounting holes, pilot holes, recesses and other cutouts before cutting. Send the exact hardware models and manufacturer drawings, drilling templates, CAD files or dimensioned sketches, or bring the parts to Geoff so we can measure them. Include the preferred location and orientation, mounting pattern, fastener size, through versus blind holes, and required or maximum safe depth. We will check clearances and confirm the revised details together before adding them to CAM.

Cabinet access, ventilation, cable passages, finger pulls and service fastener clearance holes are modeled. Hardware-specific fan/guard fixings, receiver pilots and blind mounting depths still need confirmation.

H1 applies to the panel. H2-H5 cover the cabinet option and requested additions.

- H1 - Underside controls: we can predrill joystick pilot/insert holes and mounting holes or recesses for buttons or their mounting boards where the selected hardware uses them. Provide plates/templates, fasteners, body clearances and safe depths; some buttons use retaining nuts or clips instead.
- H2 - Monitor: exact screen and bracket models, VESA or other fixing pattern, screw size and permitted engagement, body and connector dimensions, weight and desired screen position.
- H3 - Cabinet fittings: confirm the modeled service-door clearance holes against actual screws, washers and threaded receivers. Provide templates for receiver pilots, other brackets, deck keepers, or optional hinges/latches.
- H4 - Extra openings: speaker/grille and fan/filter sizes, power or USB panels, cable grommets, and electronics mounting boards. Supply templates, clearances and preferred locations.
- H5 - Base and restraint: feet, levelers or casters, their mounting plates/patterns and fasteners, plus the proposed anti-tip attachment. Confirm the resulting cabinet height and support arrangement.

Drawing coordinates and DXF units are inches. STEP stores geometry in millimeters at exactly 25.4 mm per inch. Confirm the panel width on import as 32.500 in or 825.500 mm. The review drawings cover finished projections and edge bands.

## Review together

- Approve the panel pattern, trim bezel, stock and finish.
- Match-mark actual controls, cup holders and mounts. Confirm underside clearances and all fixing details.
- For the cabinet, check deck height, monitor and service access, and agree on the restraint and site conditions.
- Use **CAM-review.md** to qualify the actual controller, post, tools, setup and operator-run test cuts.

The JSON parameters document the editable inputs. The workspace generator and pinned dependencies are described in the project README. Exports provide review geometry only.
