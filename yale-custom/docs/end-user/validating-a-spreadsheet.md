# Check a Yale Custom 2.0 spreadsheet

Check a sheet before you prepare it, while problems are still easy to find and correct. Select your saved Yale Custom 2.0 CSV and run **Check against Yale rules and ArchivesSpace limits**, then read the report that opens. Open `<name>-validation.xml` beside the CSV and compare the `components` value on the opening `<validation-report>` tag with the number of components you intended to describe. Keep both header rows in the CSV. Each level `0` date row belongs to the preceding component and adds nothing to the count. Each finding about a cell gives its row and your label for the column. Findings about the header or the file refer to the part of the sheet to correct.

| Marker | What to do |
| --- | --- |
| [B] Blocked | Correct the source and run the check again. |
| [R] Reported and allowed | Review the value. It may be right as it is: an unusual container indicator, for example, can stay if it reflects the repository's own numbering. |
| [F] Changed during preparation | Open **Changes during preparation**, compare the prepared value with what you entered, and decide whether to change the CSV. The report might show, for instance, `Box 007` becoming `7`. |

Every report lists the checks that were run. For a CSV, **Check against Yale rules and ArchivesSpace limits** tests both, using the limits that import preparation applies. For an EAD, the same action checks the description and hierarchy this workflow can read. ArchivesSpace itself checks that identifiers are unique when you import, and live Yale vocabulary values and authority identities lie outside what an offline check can see.

Reports are saved beside the input as `<name>-validation.html` and `<name>-validation.xml`; open the HTML directly if it does not open on its own. To keep this run's report, copy it before you run the next action on the same input. Once you have corrected the CSV, prepare the EAD again and review its tree.
