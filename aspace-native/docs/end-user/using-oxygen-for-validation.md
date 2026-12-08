# Check a native CSV or EAD in oXygen

Use this guide to inspect a native importer CSV, or an EAD2002 or EAD3 export, in the `aspace-native` oXygen project. **Check against importer rules** produces a report on the selected file. For a CSV, the report describes row problems in plain language before you try a load. For EAD, it lists what this workflow can read and any concerns about flattening it into a CSV. The check is optional.

ArchivesSpace **Only validate** is a different check: it tests whether a native CSV can load at the Resource and location you selected in ArchivesSpace. The oXygen report covers the file alone.

## Run the check

1. Open the complete `aspace-native` oXygen project, as described in [Start with the ArchivesSpace native spreadsheet](initial-setup.md).
2. Open the CSV or EAD file and add it to the Project panel if needed.
3. In the Project panel, right-click the file and choose **Transform > Transform with…**. Choose **Check against importer rules**, then click **Apply selected scenarios**.
4. Open `<source-name>-native-validation.xml` beside the input file.

## Read the report

The report is an XML file. Near the top, `source` gives the file checked; confirm it is the one you selected. For a CSV, compare `row-count` with the number of data rows you meant to check; for EAD, compare `components` with the components you expected. Then read `error-count`, `warning-count` and `info-count`, and the messages below them. CSV issues include a row number where one applies.

| Input | What the report shows | Confirmed elsewhere |
| --- | --- | --- |
| Native importer CSV | Row issues such as missing Resource identification, hierarchy jumps, dates, or incomplete containers. | Acceptance at a particular loading location, through **Only validate** in ArchivesSpace. |
| EAD2002 or EAD3 | Whether components can be read, and which EAD values fall outside the native template, such as more than one digital object per component, or container types absent from the template. | Formal EAD schema validity, and whether every EAD detail is kept in the CSV. |

Points to keep in mind:

- The check reads the field codes from CSV row 1 and starts on the data at row 3. For a CSV made from the workbook, follow the [Data sheet instructions](initial-setup.md#start-a-spreadsheet).
- Compare the row count with your sheet even when there are zero errors, and especially when the report shows zero data rows.
- The check covers selected rules and vocabularies. Levels, container types, date types and date labels are compared with a bundled Yale TEST snapshot from November 17, 2026, and the check runs offline. Codes and display labels are both accepted, such as `series` or `Series`.
- Give each filled date group a date type. A blank date label defaults to creation during loading.
- An information message reminds you that loading the same sheet twice adds a second set of archival objects.
- After correcting a CSV error, run the check again on the corrected file.
- **Generate PDF** and **Generate MARCXML** produce output even from a CSV with errors, so run **Check against importer rules** before an intended load.

## When a CSV will be loaded

Run ArchivesSpace **Only validate** on the exact CSV and loading location you intend to use; that is the check of the actual load. The oXygen report adds readable findings on the file, and **Only validate** is the check that counts for the load.

The [native spreadsheet guide](archivesspace-bulk-ao-import-field-guide.md) explains how the sheet's hierarchy relates to the location you select for the load.

**Validate MARCXML against schema** is a separate oXygen action. It tests the structure of a MARCXML file against the bundled MARCXML schema; the completeness of the catalog record is a matter for review.
