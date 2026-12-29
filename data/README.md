# Data dictionary

All tables: CSV, UTF-8, comma-separated, one header row.

## objects.csv
One row per museum object. `pair` 1–5; `side` unnamed / captioned; `museum`; `inventory_no`; `title_in_catalogue` as in the online record; `title_translation` ours; `photographer_in_record`, `date_in_record` as in the record, empty if none was noted; `name_given` by the captioned side; `record_url`; `image_file` in `images/`; `image_rights`. All records were opened on 24 December 2026.

## match_results.csv
One row per compared pair, 5 expected matches and 40 controls. `candidates`: SIFT points that pass the ratio test (0.75); `agreeing_points`: those that fit one affine map within 4 px (MAGSAC); `share_of_frame_covered`: area of their convex hull divided by the frame of image a; `median_residual_px`: median distance after mapping; `largest_zone_shift_px`: largest median shift among the nine zones. Pixels refer to images scaled to a height of 1100.

## match_points.csv
Every agreeing point: position in image a (`xa_px`, `ya_px`), in image b (`xb_px`, `yb_px`), `residual_px`. The origin is the upper left corner of the image scaled to a height of 1100. The Paris image is first cropped to the photograph (fractions 0.281, 0.214, 0.704, 0.670 of width and height: left, top, right, bottom).

## match_zones.csv
The same residuals as median shifts (`median_dx_px`, `median_dy_px`) in a grid of 3 × 3 zones (`row`, `column` from the upper left), zones with more than two points. A moved camera would give different shifts for near and far objects.

## devos_pair.csv
Comparison of the two portraits: `feature`, value for `man` and `woman`, sources, and `weight`: whether the feature was used in selecting the pair.

## images/
Files as downloaded on 24 December 2026, unchanged. Rights: `../figures/CREDITS.csv`.

## catalogue_records/
Saved records: Rijksmuseum linked data (JSON), Nordiska museet through K-samsök (XML), RKD Knowledge Graph (JSON extracts, ODC-BY 1.0; the name of a former private owner is left out of `rkd_11803.json`). `rkd_marks_261-262_1782-1783.json` holds the panel marks of both portraits.
