# Generate draft MARCXML from a native CSV or EAD

Use **Generate MARCXML** to view a native importer CSV, or an EAD2002 or EAD3 export, as a draft collection-level catalog record. The draft is written as `<source-name>-native-marcxml.xml` beside the input. Importing it into a catalog, and judging whether the description is complete, remain separate steps.

## Generate and review

1. Open the complete `aspace-native` oXygen project, as described in [Start with the ArchivesSpace native spreadsheet](initial-setup.md).
2. Open the CSV or EAD file and add it to the Project panel if needed. Right-click **that input file** and choose **Transform > Transform with…**.
3. Choose **Generate MARCXML**, then **Apply selected scenarios**.
4. Open the draft and compare its collection information with the source. From a native sheet, the draft can include the EAD ID in 035 $9 and the call number in 099 $a. The sheet's titles, dates and extents describe its component rows, so for the collection title, dates, extent, language and notes, generate the draft from the Resource's EAD export. A sheet with only an EAD ID gives a partial draft.
5. To check the XML structure, open the draft and run the **Validate MARCXML against schema** scenario on it. If that scenario is missing from the list, choose **Document > Validate > Validate with…** and select `src/schemas/standard/marcxml/MARC21slim.xsd` in the project folder. Both methods check the structure of the selected MARCXML file.

ArchivesSpace can also export MARCXML for an existing Resource through **Export > Download MARCXML**. That record comes from ArchivesSpace itself, separate from this oXygen scenario. Each run of the oXygen scenario uses the same output filename.
