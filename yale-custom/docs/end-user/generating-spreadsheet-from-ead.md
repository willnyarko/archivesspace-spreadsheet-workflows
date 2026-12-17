# Make a Yale Custom 2.0 spreadsheet from EAD

Flattening an EAD produces the whole finding aid as a spreadsheet you can read and work in. Select the exported EAD2002 or EAD3 XML and run **Generate spreadsheet from EAD**. Read the report, then open `<name>-yale-custom.csv` beside the XML. If the action fails, the CSV is empty and the reason appears in the report.

The CSV contains all catalog columns in their default order, with field codes in row 1 and labels in row 2. Collection information appears once, on the first component row, or on a row of its own if the collection has no components. When a component has more than one date, the extra dates occupy additional rows with level number 0, so the sheet can have more rows than there are components. Bulk dates carry the value `bulk` in the corresponding date type column.

Container barcodes and locations have columns of their own. Repeating creators, subjects and extra container details are recorded as generated lists, and other source details may appear as readable text. Keep the original EAD, which holds the full structure. The columns are described in the [CSV field guide](../reference/field-contract.md).
