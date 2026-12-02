# Start with the ArchivesSpace native spreadsheet

This route adds archival objects to an **existing ArchivesSpace Resource**. The native importer spreadsheet is the file ArchivesSpace loads, and the loading itself happens in ArchivesSpace. The oXygen project is optional: it can check a CSV, make a review PDF or draft MARCXML, and turn an EAD2002 or EAD3 export into a native CSV.

| If you have… | And want to… | Start with… |
| --- | --- | --- |
| A native importer CSV | Check rows before an intended load | [Checking a CSV or EAD](using-oxygen-for-validation.md) |
| A native importer CSV or supported EAD export | See a review copy | [Generating a PDF](generating-pdf-from-a-collection.md) |
| An EAD2002 or EAD3 export | Make a native importer CSV | [Generating a spreadsheet from EAD](generating-spreadsheet-from-ead.md) |
| A native importer CSV or supported EAD export | Make a draft MARCXML record | [Generating MARCXML](generating-marcxml.md) |
| A native importer spreadsheet ready for ArchivesSpace | Add archival objects | [Preparing and loading a native spreadsheet](archivesspace-bulk-ao-import-field-guide.md) |

## Start a spreadsheet

In the [native CSV template](../../templates/native-importer-template.csv), the codes and labels are in rows 1 and 2, and archival objects begin on row 3. In the [workbook template](../../templates/native-importer-template.xlsx), use the **Data** sheet: codes and labels are in rows 4 and 5, and the first data row is 6. In either template, leave column A empty on each data row.

For oXygen, save a separate UTF-8 CSV copy with the code row, label row and data. From the workbook, leave out its three introductory rows so that cell A1 begins with "ArchivesSpace field code". Keep the original workbook for direct loading or further editing. For the fields and loading steps, see [Preparing and loading a native spreadsheet](archivesspace-bulk-ao-import-field-guide.md).

## Open the project

You need oXygen XML Editor, the complete `aspace-native` folder, and the input file. Keep `native-importer-project.xpr` and `src/` together, because the scenarios use files beside the project file. If the folder came as a ZIP file, extract it to a local folder you can write to. Open `native-importer-project.xpr` with **File > Open** and confirm that the project appears in the Project panel.

Open the input file and add it to the Project panel if needed. Right-click **that input file**, choose **Transform > Transform with…**, select the scenario, and choose **Apply selected scenarios**. The output is written beside the selected file, under its name with a suffix for the scenario. A second run of the same scenario reuses that name, so keep a copy of any earlier result you need.

The project accepts EAD2002 and EAD3 exports and UTF-8 CSV.

## Before adding anything in ArchivesSpace

Review the spreadsheet, the Resource, and the loading location you intend to use. In the **Load via Spreadsheet** dialog, run **Only validate** first, then clear that option for the actual import and review the added archival objects. The oXygen report reflects the spreadsheet alone, independent of the loading location you choose in ArchivesSpace. Loading the same rows twice adds a second set of objects.
