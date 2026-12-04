# Source data

| Source | Files under `raw/` | Contents and role |
|---|---|---|
| UCI 697, Predict Students' Dropout and Academic Success | `uci697.csv` | 4,424 higher-education records. Used for the A cohort audit, horizon models and transfer. |
| UCI 349, Open University Learning Analytics Dataset (OULAD) | `oulad_uci.zip` | Complete original ZIP, downloaded from UCI for this public fork,, including seven CSV tables and `OULAD.names`. Used for the B cohort. `studentInfo.csv` has 32,593 student–module–presentation records; `studentVle.csv` has click counts by student, site and day. |
| UCI 320, Student Performance | `student-mat.csv`, `student-por.csv` | 395 mathematics and 649 Portuguese subject records. Both semicolon-delimited files are used in the C audit and consistency check. |
| Legacy convenience copy | `uci320.csv` | A comma-delimited copy of the 649 Portuguese rows. Retained from the team archive for reference; the analysis reads the two subject source files above. |

From the project root, run `python src/prepare_data.py` to extract OULAD into `data/raw/oulad/`. The public GitHub fork supplies A and C. Fetch the [complete OULAD ZIP](https://archive.ics.uci.edu/static/public/349/open+university+learning+analytics+dataset.zip) into `data/raw/oulad_uci.zip` before running the preparation command. The extracted VLE table alone is about 454 MB. Use the identifiers above when referring to the original public UCI records.
