# Prepare a Yale Custom 2.0 EAD for import

This step turns your spreadsheet into a file ArchivesSpace can import. Select the saved CSV and run **Generate EAD for ArchivesSpace import**. The action checks the sheet, builds the Resource and its components, and then checks the resulting EAD2002 against the schema and the local rules. Read the report that opens. When every check passes, the report links to `<name>-aspace-ready.xml`, saved beside the CSV. If something blocks preparation, the earlier result is replaced with a notice that preparation stopped; correct the CSV and run the action again.

Importing the file creates a new Resource with the collection values you supplied. Each missing value is filled with a placeholder, listed in the report for review in ArchivesSpace. A missing call number gets a distinct placeholder identifier on every run, so use the identifier in the prepared EAD you actually import to find that Resource. ArchivesSpace assigns the component Ref IDs. Barcodes and locations from the source are left out of the import file.

Before importing, select the prepared XML and run **Preview finding aid tree**. Once the placement is right, [import the EAD or merge an addition](importing-ead-into-archivesspace.md).
