# Compatible cabinet proposal

Open **index.html** for the offline 3D review. Use the companion **review-drawings PDF** to view or print the dimensioned copies. Tables and static views are available with scripting or graphics disabled.

This arcade cabinet is an automated mockup for Joe's review. We can make any modifications needed. The STEP assembly contains named plywood cores and the unchanged panel at Z=37.750 in (player face). The two DXFs are inch sheet layouts. CUT_CORE and CUT_THRU identify candidate geometry. REVIEW_HOLD keeps the side profile corner and screen frame parts visible for fit review. REVIEW_SHEET and REVIEW_LABELS are annotations. Confirm the side corner cleanup, hardware, banded joints and monitor before CAM.

Drawing coordinates and DXF units are inches. STEP stores geometry in millimeters at exactly 25.4 mm per inch. Confirm the panel width on import as 32.500 in or 825.500 mm. The review drawings cover finished projections and edge bands.

## Review together

- Approve the panel pattern, trim bezel, stock and finish.
- Match-mark actual controls, cup holders and mounts. Confirm underside clearances and all fixing details.
- For the cabinet, check deck height, monitor and service access, and agree on the restraint and site conditions.
- Use **CAM-review.md** to qualify the actual controller, post, tools, setup and operator-run test cuts.

The JSON parameters document the editable inputs. The workspace generator and pinned dependencies are described in the project README. Exports provide review geometry only.
