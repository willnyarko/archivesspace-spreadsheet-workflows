# Make a native spreadsheet from EAD

Use **Generate spreadsheet from EAD** for a spreadsheet view of an ArchivesSpace EAD2002 or EAD3 export. The result is a CSV with the native importer columns: a flattened view of the finding aid in the shape of the native template. The EAD stays unchanged, and what you do with the CSV is your decision.

## Generate the CSV

1. Export the EAD from ArchivesSpace if needed. Open the complete `aspace-native` oXygen project, as described in [Start with the ArchivesSpace native spreadsheet](initial-setup.md).
2. Open the EAD file and add it to the Project panel if needed. Right-click **that EAD file** and choose **Transform > Transform with…**.
3. Choose **Generate spreadsheet from EAD**, then **Apply selected scenarios**. At the Resource URI prompt, leave the answer blank to use the URI in the source, if there is one. To add or override it, enter a value such as `/repositories/11/resources/13803`. For a spreadsheet view alone, the Resource URI can stay empty.
4. Open `<source-name>-native-importer.csv` beside the EAD. Row 1 holds the field codes, row 2 the labels, and each row after that is one component. The Resource call number, EAD ID and URI are repeated where available. A collection with no components gives just the two header rows.

## Read the flat view

Compare the rows and their hierarchy with the original EAD. The template has limited room for some repeated values:

- **Dates.** A single date goes in group 1. With several dates, the first inclusive date goes in group 1 and the first remaining date of another type in group 2. When the dates are all inclusive, or all of other types, the first two in source order are used. Further dates remain in the EAD.
- **Extents and containers.** Up to two measured extents and two container instances fit.
- **Notes.** The access conditions column keeps the component's access notes in source order. Each other mapped note column holds the first note of its type, with its paragraphs joined as text.
- **Access points and digital objects.** Access points go into the available slots, and the digital object columns hold one object per component. The local EAD report can flag extra digital objects and unsupported container types; compare the source for other omissions.
- **Publication and restrictions.** Component publication is set to `false`. Mapped notes have `0` in their publish columns to keep them unpublished. Digital objects have publication values when present. Access conditions, including notes such as "open for research", come from the EAD export. The ArchivesSpace **Restrictions Apply** checkbox is absent from the export, so `restrictions_flag` stays blank.

Use [Check a native CSV or EAD in oXygen](using-oxygen-for-validation.md) to read the local report on the EAD or on the resulting CSV. Each run of the scenario uses the same output filename, so keep a separate copy of any reviewed version you need.

## Using rows for a new load

The CSV is a view; loading is a separate step. To load selected rows, set their Resource identification and relative hierarchy, and leave Ref IDs blank so that new ones are assigned. Set the publication and restriction flags for the intended records: in ArchivesSpace 3.3.1, `1` in those archival object columns means true and a blank cell means false. Then follow [Prepare and load a native spreadsheet](archivesspace-bulk-ao-import-field-guide.md), including **Only validate** on the final sheet and location.
