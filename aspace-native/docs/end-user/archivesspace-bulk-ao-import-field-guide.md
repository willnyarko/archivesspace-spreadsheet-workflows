# Prepare and load a native spreadsheet

## Prepare the rows

Copy the [CSV template](../../templates/native-importer-template.csv), or use the first worksheet, **Data**, in the [workbook](../../templates/native-importer-template.xlsx). Keep the field codes and labels intact: in the CSV they are rows 1 and 2, with data from row 3; in the workbook they are rows 4 and 5, with data from row 6. ArchivesSpace uses column A to recognize headers and skips any data row with a value there, so leave column A blank on every data row.

Enter one new archival object per row, in the order it should appear, and repeat the Resource URI or EAD ID on every row. Before assigning hierarchy numbers, decide whether to load at the Resource, beside an existing component, or beneath it. For an addition, first confirm how your repository will describe it: a new series belongs at the Resource, and files joining an existing series need that series as their parent.

| Select in the ArchivesSpace tree | First row in the sheet | Where the new record goes |
| --- | --- | --- |
| Resource | `hierarchy = 1` | Under the Resource |
| Existing series, e.g. Correspondence | `hierarchy = 2` | Under Correspondence, as a child |
| Existing series, e.g. Correspondence | `hierarchy = 1` | Beside Correspondence, as a sibling |

The `level` column describes the record, for example `file` or `series`; a file can be a child or a sibling. After a row at 1, a row at 2 belongs under that new row, and a second consecutive 2 shares the same parent. Compare the result with your intended arrangement using the [hierarchy examples](archivesspace-bulk-ao-import-hierarchy.md).

## Resource identification

| Field name | Field code | Required? | Description | Notes |
| --- | --- | --- | --- | --- |
| Call number | `collection_id` | No | The collection's call number. | ArchivesSpace ignores this column during loading. To record the call number on the collection, use the **Identifier** field in the ArchivesSpace staff interface. When an EAD is flattened into this format, for example by the oXygen project, this column holds the collection's call number. |
| EAD ID | `ead` | Yes, if Resource URI is empty | The EAD ID of the existing Resource. | Copy the ID from the Resource, for example `beinecke.gissing`. When both identifying columns are filled, ArchivesSpace checks the Resource URI first. |
| Resource URI | `res_uri` | Yes, if EAD ID is empty | The ArchivesSpace URI of the Resource. | ArchivesSpace assigns this URI when the Resource is created. It is unique to the collection and takes the form `/repositories/11/resources/13862`. |

## Archival object information

| Field name | Field code | Required? | Description | Values | Notes |
| --- | --- | --- | --- | --- | --- |
| Title | `title` | Yes, if begin and expression are empty | The title of the archival object. | Free text | A date expression or begin date in the first date group can identify a component with a blank title. |
| Component Unique Identifier | `unit_id` | No | The archival object's own identifier. | | Many components need no unit ID. Some collections use a labeled numeral such as "Series I" for a series, and some file- and item-level components hold accession numbers such as "2016-ycal-0060-0001". In an EAD export the collection's call number appears in a unitid element; in this sheet it belongs in `collection_id`. |
| Hierarchical Relationship | `hierarchy` | Yes | Position relative to the selected loading location and the preceding rows. | Whole numbers, starting at 1 or 2 as shown above | A nested row goes under the nearest preceding row one number lower. The number can rise by one at a time or drop several levels at once. |
| Description Level | `level` | Yes | The level of description. | The Yale TEST snapshot from November 17, 2026 includes `collection`, `file`, `item`, `otherlevel`, `recordgrp`, `series`, `subgrp` and `subseries`, with their display labels, for example `Series` and `Sub-Series`. | For `otherlevel`, enter the descriptive term in `other_level`. ArchivesSpace checks its configured level vocabulary during loading. |

## Dates

| Field name | Field code | Required? | Description | Values | Notes |
| --- | --- | --- | --- | --- | --- |
| Date(1) Label | `dates_label` | No | What the date represents. | Agent Relation; Broadcast; Copyright; Creation; Deaccession; Digitized; Event; Existence; Issued; Modified; Other; Publication; Usage; Record Keeping | A blank label defaults to creation. ArchivesSpace reports and omits a date with an unrecognized label; the archival object then still needs a title or another usable date. |
| Date(1) Begin | `begin` | Yes, if title and expression are empty | The start of the date range. | YYYY, YYYY-MM or YYYY-MM-DD | |
| Date(1) end | `end` | No | The end of the date range. | YYYY, YYYY-MM or YYYY-MM-DD | |
| Date(1) Type | `date_type` | Yes for a filled date group, in the oXygen check | The kind of date. | `single`, `inclusive`, `bulk`, `range`, or their display labels | ArchivesSpace 3.3.1 treats a blank type as inclusive. Enter the intended type so the local check and the load give the same result. |
| Date(1) expression | `expression` | Yes, if title and begin are empty | The date as written in the description. | Free text | A row without a title needs a date, or ArchivesSpace rejects the row. Check this before loading; anything missed can be fixed directly in ArchivesSpace afterward. |

## Containers

| Field name | Field code | Required? | Description | Values | Notes |
| --- | --- | --- | --- | --- | --- |
| Container Instance Type | `cont_instance_type` | Yes, if the row has container values | The kind of instance that links the archival object to its containers. | Mixed Materials; Realia; Audio; computer disks/ tapes; graphic materials | Usually "Mixed Materials". |
| Top Container type | `type_1` | Yes, if the row has container values | The type of the top container. | A code or label from the bundled Yale TEST snapshot, such as `Box`, `Folder`, `case` or `Volume` | Choose the type of the actual container. The snapshot's oversize types are `oversize_box` and `oversize_folder`. Indicator text such as `11 (Oversize)` is a separate matter from the type. |
| Top Container [indicator] | `indicator_1` | Yes, if the row has container values | The identifier of the top container. | Numeric; alphanumeric | Usually a positive number. Alphanumerics such as 4A may be allowed, depending on the repository or collection, but are rare: they mostly serve as a workaround when a box or folder is added after numbering is complete. Where a collection numbers its containers with whole numbers only, keep to that. ArchivesSpace saves a blank indicator as "Unknown", so check this column on every row with container information. |
| Barcode | `barcode` | No | The top container barcode. | Text | Keep leading zeros. The native loader can use the barcode to match or create a top container. Edit an existing container's barcode in ArchivesSpace. |
| Child type | `type_2` | Yes, if a child indicator is filled | The type of container inside the top container. | Local check: `Box`, `Folder`, `Item`, `Volume`, `Reel` | A child container needs a top container on the same row. |
| Child indicator | `indicator_2` | Yes, if Child type is filled | The identifier of the child container. | Numeric; alphanumeric | As for the top container indicator; follow local processing policy where needed. Use a hyphen for a range of folders under one title, for example `2-4`. |

## Additional fields

The [field inventory](../archivesspace-bulk-ao-import-fields.csv) lists all 152 template columns, including the header marker. Leave unused cells blank, and fill the first group before adding a second date, extent or container instance.

| Area | What to enter |
| --- | --- |
| Language and extent | Use the language and script columns for the component. For a measured extent, enter both `number` and `extent_type`. |
| Notes | Enter note text in its `n_` column, such as `n_scopecontent`. For a descriptive note such as scope and content, enter `1` in its matching `p_` column to publish it or `0` to keep it unpublished. In ArchivesSpace 3.3.1, an empty publish cell follows the archival object's setting. |
| Identifiers | Leave `ref_id` blank so that ArchivesSpace assigns a new Ref ID. Use `unit_id` for a component identifier that should be visible in the description. |
| Publication and restrictions | In the ArchivesSpace 3.3.1 native CSV loader, only `1` sets the archival object's `publish` or `restrictions_flag` to true; `0`, a blank cell or the word `true` sets it to false. Review those settings on the loaded record. |
| People, families, corporate bodies, subjects and digital objects | Use the matching group of columns in the template, and check the linked records and descriptions after loading. |

## Validate, load and review

1. Open the existing Resource in the intended ArchivesSpace repository. Select the Resource, or the exact component where the new objects should go. Confirm the highlighted row, choose **Edit**, then **Load via Spreadsheet**.
2. Select your completed CSV or XLSX. If the dialog offers a choice of what to add, select archival objects. Check **Only validate** and submit. Read the background job's row messages, including any skipped children. Correct errors and repeat the check with the corrected sheet. [Example validation dialog](../assets/load-spreadsheet-only-validate.png)
3. Return to the same location, choose the checked file, clear **Only validate**, and submit once. Download the job-result CSV and read the message for each row, even when the job status is **Completed**. Open the Resource tree and compare the new rows, their order, parentage, dates and containers with your sheet. [Example completed job](../assets/bulk-import-job-completed.png) · [Example Resource tree](../assets/post-load-resource-tree.png)
4. If a load reports errors, check what the job actually created before retrying. Repeating rows that already loaded creates additional records.
