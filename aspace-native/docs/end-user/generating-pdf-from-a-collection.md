# Generate a review PDF from a native CSV or EAD

Use **Generate PDF** to read the description in a review layout before deciding what to do next. The input can be an ArchivesSpace native importer CSV or an EAD2002 or EAD3 export. The PDF is a read-only view of selected content: the source stays as it was, and validation and loading are separate steps.

## Generate and review

1. Open the complete `aspace-native` oXygen project, as described in [Start with the ArchivesSpace native spreadsheet](initial-setup.md).
2. Open the CSV or EAD file and add it to the Project panel if needed. Right-click **that input file** and choose **Transform > Transform with…**.
3. Choose **Generate PDF**, then **Apply selected scenarios**.
4. Open `<source-name>-native.pdf` beside the input. Check the collection identity, object order and hierarchy, dates, containers and page layout against the source material.

## What to expect

When a sheet starts at hierarchy 2, the PDF begins with the children you entered and shows their descendants beneath them. A hierarchy-1 row that follows starts a new branch beside them. The existing parent in ArchivesSpace lies outside the sheet, so for the full collection context after loading, generate the PDF from the Resource's EAD export.

Component access notes appear as written. In a native CSV, an explicit `1` in **Restrictions Apply** also adds a **Restricted** label.

In a native CSV component title, `Review of <title>The Book</title>` prints as “Review of *The Book*.” Use `&amp;` for an ampersand in a marked title. If the field contains incomplete or unsupported markup, the PDF displays the original text so you can review it.

For a CSV, the collection heading can be the call number or EAD ID, and the default collection values include "undated" and zero linear feet. An EAD export includes the Resource description itself. Check the title, extent and date before sharing the PDF.
