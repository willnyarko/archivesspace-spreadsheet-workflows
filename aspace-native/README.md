# ArchivesSpace native spreadsheet

This workflow uses the spreadsheet that ArchivesSpace itself accepts, for adding archival objects to an existing Resource. Start from the [native CSV](templates/native-importer-template.csv) or the [Excel workbook](templates/native-importer-template.xlsx). In the CSV, row 1 holds the field codes and row 2 their labels. In the workbook, work on the Data sheet and enter your first object on row 6. Each importer field is explained in the [field guide](docs/end-user/archivesspace-bulk-ao-import-field-guide.md), and every template column is listed in the [field inventory](docs/archivesspace-bulk-ao-import-fields.csv).

oXygen is optional here. Open [native-importer-project.xpr](native-importer-project.xpr) in oXygen XML Editor when you want to check a UTF-8 CSV, produce a review PDF or draft MARCXML, or turn an EAD2002 or EAD3 export into a native CSV. Keep the project file beside its `src/` folder. For oXygen, save workbook data as a separate CSV that begins with the field codes. In the Project panel, select the input file, choose **Transform > Transform with…**, and apply the scenario you need.

When the spreadsheet is ready, open the intended Resource or component in ArchivesSpace and choose **Load via Spreadsheet**. Run **Only validate** first, then load the spreadsheet.

For step-by-step guidance, begin with [Start with the ArchivesSpace native spreadsheet](docs/end-user/initial-setup.md).
