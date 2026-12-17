# Yale Custom 2.0 CSV field guide

This guide explains how a Yale Custom 2.0 sheet is put together, so that you can describe a collection with confidence and know what preparation will do with each value.

Start from a copy of the [starter CSV](../../templates/yale-custom-template.csv). Its 21 columns cover the fields used in most description. Keep both header rows: row 1 identifies each field by a permanent code, and row 2 holds labels you are free to rename. Your data begins on row 3.

**To add a field**, open [available-columns.csv](../../templates/available-columns.csv), find the label you want in row 2, and copy both of its header cells into a new column of your working sheet. For example, copy `phystech` and **Physical / technical requirements**, then enter handling information on the relevant component row. Copy the code exactly, since an optional field is recognized by its code, and use each code only once. You can reorder whole columns, remove optional ones, and add columns of your own for tracking, which are ignored during preparation. Save as UTF-8 CSV. A CSV stores only the text of each cell; colors, column widths and hidden columns remain in your spreadsheet program.

## Collection and components

Enter **Collection name** and **Call number** once, each in its own column, usually beside the first component. Other collection fields work the same way. Repeating an identical value is fine, but conflicting values block preparation. A collection with no components can be described on a single row of collection information.

Every file needs three columns: **Level number** (`depth`), **Level type** (`level`) and **Title** (`title`). Each component needs its level number, its level type, and at least one of a title, a date expression or a begin date, so you can leave the Title cell blank when a date identifies the component. To mark the title of a work within a title, wrap it in a balanced `<title>…</title>` pair.

The hierarchy comes from the level numbers. The first component is at level 1. A row one level deeper belongs to the component above it, and a row that returns to an earlier level starts a sibling there. Each row can go at most one level deeper than the row before, to a maximum of 12. The configured level types are series, subseries, file, item and accession, and their case and spacing are normalized. If the level types appear in an unusual order, this is reported and the order is kept, so you can review it in the tree.

| Level number | Level type | Series Number | Title |
| --- | --- | --- | --- |
| 1 | series | 1 | Correspondence |
| 2 | file | | Incoming letters |
| 2 | file | | Outgoing letters |
| 1 | series | 2 | Writings |

**Series Number** (`series_no`) takes a whole number. On a series, it becomes the component unit identifier that ArchivesSpace displays. On any other level, a number is reported and left out.

## Dates

All seven date columns come in the starter for convenience, and you can remove any of them. A **Date expression** is free text, such as `spring 1995`. The structured fields take the beginning and ending year, month and day in separate cells. For May 1995, enter `1995` in **Year begin** and `5` in **Month begin**, and leave **Day begin** empty. A year on its own also works. An end date needs a begin date. Calendar dates and their order are checked. You can use a date expression, structured dates, or both, each independently of the other.

To give a component another date, insert a row directly below it, enter `0` under **Level number**, leave **Level type** blank, and fill in only the additional date. More date rows can follow before the next component. For the Resource's own date, use the **Collection** date columns.

Use the optional **Date type** (`date_type`) column to mark a component date as `bulk` or `inclusive`. Each date has its own type. For example, a component can have an inclusive range of 1910–1940 and a level 0 row with `bulk` and a single **Year begin** of 1925. Leave **Year end** blank for that single year. Use **Collection date type** (`col_date_type`) for the collection's date. A blank or omitted type defaults to `inclusive`.

## Containers, extents, language and notes

| What you want to describe | What to enter |
| --- | --- |
| Box and folder | Enter the numbers in **Box (numbers only)** (`top_ind`) and **Folder (numbers only)** (`child_ind`). A child container needs its top container. For a folder that stands on its own, use `top_ind` and set **Top container type** (`top_type`) to `folder`. **Child container type** (`child_type`) can also override its default on any row. |
| Local numbering | Common forms are normalized: `Box 007` becomes `7`, and `02 - 04` becomes `2-4`. Other numbering, such as `2a` or `10/11`, is reported and kept. The **[F]** marker identifies these changes, and **Changes during preparation** lists each original entry beside its prepared value. |
| Extent | Supply a number of zero or more together with its unit, for example `2.5` and `linear feet`. An unfamiliar unit is reported and kept. For a prose description of a component, use **Physical description** (`physdesc`). |
| Language | Use **Language** for a particular component and **Collection language** for the Resource. **Finding aid language** and **Finding aid script** describe the finding aid itself. Enter a code, or a configured display name that identifies one language unambiguously. |
| Notes | Enter the text on the component row, or use the matching **Collection** column to enter it once for the whole collection. For instance, `scopecontent` describes a component and `col_scopecontent` describes the whole collection. A blank line within a note cell starts a new paragraph, including in **Collection abstract**. |

When collection values are missing, even when their columns are absent altogether, preparation continues with a default for each. Every default supplied is listed in the report, such as `UNNAMED-COLLECTION`, a dated `NO-CALL-NUMBER-…` identifier, `DATE-NOT-PROVIDED`, zero linear feet, undetermined language (`und`), or the default finding aid script (`Zyyy`). Review these on the imported Resource.

## Columns in a flattened finding aid

A flattened finding aid has both header rows and every field, in the default order. The repository, finding aid identifier, URL and bibliographic identifier fields can support cataloging. Columns such as **Other dates**, **Other notes** and **Digital objects** contain source details as readable text, and **Creators**, **Access points** and **Container details** can hold generated lists. Keep each list on its own row when you want to retain the source information. Barcodes and locations remain visible in this view; import preparation leaves them out.

For the full set of labels and codes, see [available-columns.csv](../../templates/available-columns.csv). Maintainers update the [field catalog](../../src/vocabularies/csv-fields.xml), which governs the codes, their order, their labels and the role of each field.
