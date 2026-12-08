# Start with Yale Custom 2.0

Yale Custom 2.0 is a spreadsheet format for describing a collection, together with oXygen actions that check it and turn it into EAD for ArchivesSpace. The same actions also work on an EAD export, so you can bring an existing finding aid into a spreadsheet as well.

Extract the complete package to a folder where you can save files. Open `yale-custom-project.xpr` in oXygen XML Editor, and keep it beside its `src/` folder, where the actions live.

To describe a collection, make a working copy of the [starter CSV](../../templates/yale-custom-template.csv). Enter the collection information once and begin the components on row 3. The [CSV field guide](../reference/field-contract.md) shows how to build a hierarchy, choose how precise each date is, and add optional fields. Save the file as UTF-8 CSV.

To work from an ArchivesSpace export, select the EAD2002 or EAD3 XML file. If what you want is a flat spreadsheet, go straight to [Generate spreadsheet from EAD](generating-spreadsheet-from-ead.md).

Every action runs the same way. Open the input file in oXygen and add it to the Project panel if it is not already there. Right-click it, choose **Transform > Transform with…**, select the action and click **Apply selected scenarios**. The results are written beside the input. A new run on the same source replaces the previous report, so save a copy first if you want to keep its findings or its record of original and prepared values.

| Action | Select this input | What you get |
| --- | --- | --- |
| [Check against Yale rules and ArchivesSpace limits](validating-a-spreadsheet.md) | CSV or EAD | A report that opens in the browser |
| [Preview finding aid tree](validating-archivesspace-ead.md) | CSV or EAD | An expandable tree with its findings |
| [Generate EAD for ArchivesSpace import](generating-archivesspace-import-ead.md) | CSV | An import file and a report with a link to it |
| [Generate spreadsheet from EAD](generating-spreadsheet-from-ead.md) | EAD | The full Yale Custom 2.0 CSV and a report |
| [Generate PDF](generating-pdf.md) | CSV or EAD | A review copy |
| [Generate MARCXML](generating-marcxml.md) | CSV or EAD | A draft collection catalog record and a report |

For an ArchivesSpace import, the usual sequence is to check the CSV, prepare its EAD, and preview the prepared EAD. When the hierarchy looks right, continue to [Import and review in ArchivesSpace](importing-ead-into-archivesspace.md).
