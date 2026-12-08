# Place new records with the hierarchy column of the ArchivesSpace native spreadsheet

**Date updated:** 2026-12-07

## Choose the loading location

A spreadsheet adds one archival object per row to an existing Resource. Think of **Add Child** and **Add Sibling** in the staff interface. Select *Correspondence* in the tree. A first row with `hierarchy = 2` goes under Correspondence as its child. A first row with `hierarchy = 1` goes beside Correspondence as a sibling. At the Resource itself, start with 1 to place the first record directly under it.

For the rows that follow, read down the sheet. With Correspondence selected, a sequence of `1, 2, 2` adds a sibling of Correspondence and two children of that new sibling. In a sequence of `2, 1`, the first row becomes a child of Correspondence and the second shares Correspondence’s parent. A number may rise by one at a time or drop several levels.

Use `level` for the kind of record, such as series or file. Use `hierarchy` and row order for its position in the intellectual arrangement. Use the container columns for its physical housing. One file-level record may describe several folders.

1. Decide which existing record will be the parent of the new records in the finding aid.
2. Open the intended Resource or component in **Edit**. Check the highlighted row and the address. A [selected Resource](../assets/select-resource-component.jpeg) ends in `#tree::resource_[ID]`. A [selected component](../assets/select-lower-component.jpeg) ends in `#tree::archival_object_[ID]`.
3. Choose **Load via Spreadsheet** at that location. Use **Only validate** on the sheet there. After loading, read the row messages and expand the intended parent in the Resource tree. Check the titles beneath it and the order of its children. A completed job can still place valid rows under a different parent than you intended. The native loader creates additional objects each time successfully loaded rows are submitted.

The scenarios below show:

1. a new collection,
2. an addition to that collection in one place, and
3. an addition to that same collection in several places.

The second and third scenarios each show more than one way to reach the same end goal or arrangement.

## Scenarios

### Scenario 1: Adding records to a new collection

#### Background context

The **Rosina Offeibea papers** is a *new collection*. Its Resource record is in ArchivesSpace, and the processing archivist or archives assistant has arranged and described the collection and is ready to add its archival objects.

#### Overview of approach

This collection has no archival objects in ArchivesSpace yet: loading one spreadsheet at the Resource would be enough. Each series row would take `hierarchy` 1 and each file row would take 2. A title split across three folders in the first box needs only one file-level row.

#### Goal

```
Rosina Offeibea papers (Collection)                                               (must already be in ArchivesSpace)
├── Series I: Correspondence (series), 1968-1976                                  (new)
│   ├── Incoming letters (file), 1968-1974                   [Box 1, Folder 1]    (new)
│   └── Outgoing letters (file), 1969-1976                   [Box 1, Folder 2-4]  (new)
└── Series II: Subject files (series), 1979-1982                                  (new)
    ├── Research topics (file), undated                      [Box 2, Folder 1]    (new)
    └── Organizations and conferences (file), 1979-03-12     [Box 2, Folder 2]    (new)
```

The collection is arranged in two series: `Correspondence` and `Subject files`. It has a total of **2 boxes** containing **6 folders**. `Box 1` contains **4 folders** across **2 titles**: `Incoming letters` and `Outgoing letters`. `Box 2` has **2 folders** for **2 titles**: `Research topics` and `Organizations and conferences`, each folder mapping to exactly one title. Each of these archival objects also has a date: the two series and two of the files have year ranges (`YYYY-YYYY`), one file has a full date (`YYYY-MM-DD`), and the remaining file is undated.

#### ArchivesSpace tasks

Create the Resource record first, with minimal collection-level metadata:

- **Title:** Rosina Offeibea papers
- **Level of Description:** Collection
- **Identifier (Call number):** ROSINA-SYN-001-2026
- **EAD ID:** beinecke.rosina
- **Resource URI:** /repositories/11/resources/13862

ArchivesSpace assigns the Resource URI when the record is saved; this example uses /repositories/11/resources/13862.

#### Spreadsheet tasks

In the `hierarchy` column, every series is `1` and every file is `2`:

| `ead` | `hierarchy` | `level` | `title` | `dates_label` | `begin` | `end` | `date_type` | `expression` | `cont_instance_type` | `type_1` | `indicator_1` | `type_2` | `indicator_2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **EAD ID** | **Hierarchical Relationship** | **Description Level** | **Title** | **Date(1) Label** | **Date(1) Begin** | **Date(1) end** | **Date(1) Type** | **Date(1) expression** | **Container Instance Type** | **Top Container type** | **Top Container [indicator]** | **Child type** | **Child indicator** |
| beinecke.rosina | 1 | series | Series I: Correspondence | creation | 1968 | 1976 | inclusive |   |   |   |   |   |   |
| beinecke.rosina | 2 | file | Incoming letters | creation | 1968 | 1974 | inclusive |   | Mixed Materials | Box | 1 | Folder | 1 |
| beinecke.rosina | 2 | file | Outgoing letters | creation | 1969 | 1976 | inclusive |   | Mixed Materials | Box | 1 | Folder | 2-4 |
| beinecke.rosina | 1 | series | Series II: Subject files | creation | 1979 | 1982 | inclusive |   |   |   |   |   |   |
| beinecke.rosina | 2 | file | Research topics | creation |   |   | inclusive | undated | Mixed Materials | Box | 2 | Folder | 1 |
| beinecke.rosina | 2 | file | Organizations and conferences | creation | 1979-03-12 |   | single |   | Mixed Materials | Box | 2 | Folder | 2 |

#### Load location

- the Resource.

### Scenario 2: Adding records to an existing collection at one place

#### Background context

A staff member has found unprocessed material related to the Offeibea papers; the archivist in charge of processing the newly found material has decided that all of it will form a new series. While preparing the spreadsheet, the archives assistant notices that the date of Series II reads only "1979-1982", although "Research topics" is undated. That date can be corrected directly in ArchivesSpace; the spreadsheet only adds new records.

#### Overview of approach

The Series II correction is one change: its date **Expression** becomes "1979-1982 and undated". Series III and everything in it go in at a single place. When both are done, the hierarchy looks like this:

#### Goal

Records marked *existing* are already in ArchivesSpace; records marked *new* are added by the spreadsheet.

```
Rosina Offeibea papers (Collection)                                                 (existing)
├── Series I: Correspondence (series), 1968-1976                                    (existing)
│   ├── Incoming letters (file), 1968-1974                   [Box 1, Folder 1]      (existing)
│   └── Outgoing letters (file), 1969-1976                   [Box 1, Folder 2-4]    (existing)
├── Series II: Subject files (series), 1979-1982 and undated                        (existing, date corrected)
│   ├── Research topics (file), undated                      [Box 2, Folder 1]      (existing)
│   └── Organizations and conferences (file), 1979-03-12     [Box 2, Folder 2]      (existing)
└── Series III: Teaching Materials (series), 1980-1995                              (new)
    ├── Teaching diaries (subseries), 1980-1995                                     (new)
    │   ├── Keta school boys (file), 1980-1995               [Box 3, Folder 1]      (new)
    │   └── Nogokpo youth (file), 1990                       [Box 3, Folder 2]      (new)
    └── Comic books drafts (subseries), 1990-1995                                   (new)
        ├── Student artwork (file), 1991-1994                [Box 3, Folder 3]      (new)
        └── Adaemone nhoma lecture notes (file), 1990-1995   [Box 3, Folder 4]      (new)
```

#### Approach 1: One spreadsheet, one load

##### How it works

Series III is described entirely in the spreadsheet, and its arrangement comes from the `hierarchy` values: 1 for the series, 2 for each subseries, 3 for each file. Load the sheet at the Resource and the whole of Series III appears in ArchivesSpace already nested.

##### Spreadsheet tasks

| `res_uri` | `hierarchy` | `level` | `title` | `dates_label` | `begin` | `end` | `date_type` | `expression` | `cont_instance_type` | `type_1` | `indicator_1` | `type_2` | `indicator_2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Resource URI** | **Hierarchical Relationship** | **Description Level** | **Title** | **Date(1) Label** | **Date(1) Begin** | **Date(1) end** | **Date(1) Type** | **Date(1) expression** | **Container Instance Type** | **Top Container type** | **Top Container [indicator]** | **Child type** | **Child indicator** |
| /repositories/11/resources/13862 | 1 | series | Series III: Teaching Materials | creation | 1980 | 1995 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 2 | subseries | Teaching diaries | creation | 1980 | 1995 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 3 | file | Keta school boys | creation | 1980 | 1995 | inclusive |   | Mixed Materials | Box | 3 | Folder | 1 |
| /repositories/11/resources/13862 | 3 | file | Nogokpo youth | creation | 1990 |   | single |   | Mixed Materials | Box | 3 | Folder | 2 |
| /repositories/11/resources/13862 | 2 | subseries | Comic books drafts | creation | 1990 | 1995 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 3 | file | Student artwork | creation | 1991 | 1994 | inclusive |   | Mixed Materials | Box | 3 | Folder | 3 |
| /repositories/11/resources/13862 | 3 | file | Adaemone nhoma lecture notes | creation | 1990 | 1995 | inclusive |   | Mixed Materials | Box | 3 | Folder | 4 |

##### ArchivesSpace tasks

After loading the spreadsheet, check in the tree that Series III, its two subseries and the four files are nested as expected.

##### Load location

- the Resource, or
- Series I or Series II, which places Series III beside it as a sibling.

#### Approach 2: One spreadsheet, then move records in ArchivesSpace

##### How it works

One spreadsheet holds the seven rows for Series III, and every row has a `hierarchy` value of 1. When all seven records are loaded at the Resource, they'll appear at the same level, directly under it. They can then be nested in the ArchivesSpace tree using **Enable Reorder Mode**. Using this approach, there's no need to make any complicated decisions about hierarchy in the spreadsheet; the arrangement can be made in ArchivesSpace after the spreadsheet load.

##### Spreadsheet tasks

| `res_uri` | `hierarchy` | `level` | `title` | `dates_label` | `begin` | `end` | `date_type` | `expression` | `cont_instance_type` | `type_1` | `indicator_1` | `type_2` | `indicator_2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Resource URI** | **Hierarchical Relationship** | **Description Level** | **Title** | **Date(1) Label** | **Date(1) Begin** | **Date(1) end** | **Date(1) Type** | **Date(1) expression** | **Container Instance Type** | **Top Container type** | **Top Container [indicator]** | **Child type** | **Child indicator** |
| /repositories/11/resources/13862 | 1 | series | Series III: Teaching Materials | creation | 1980 | 1995 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 1 | subseries | Teaching diaries | creation | 1980 | 1995 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 1 | file | Keta school boys | creation | 1980 | 1995 | inclusive |   | Mixed Materials | Box | 3 | Folder | 1 |
| /repositories/11/resources/13862 | 1 | file | Nogokpo youth | creation | 1990 |   | single |   | Mixed Materials | Box | 3 | Folder | 2 |
| /repositories/11/resources/13862 | 1 | subseries | Comic books drafts | creation | 1990 | 1995 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 1 | file | Student artwork | creation | 1991 | 1994 | inclusive |   | Mixed Materials | Box | 3 | Folder | 3 |
| /repositories/11/resources/13862 | 1 | file | Adaemone nhoma lecture notes | creation | 1990 | 1995 | inclusive |   | Mixed Materials | Box | 3 | Folder | 4 |

##### ArchivesSpace tasks

After the load, the two subseries are moved under Series III in the ArchivesSpace tree, and each file is moved under its subseries.

##### Load location

- the Resource, or
- Series I or Series II, which places all seven records beside it as siblings.

#### Approach 3: More than one spreadsheet

##### How it works

This approach uses two spreadsheets, and the first adds the series on its own. Once Series III exists in ArchivesSpace, that series can serve as the load location for the second sheet. Doing so changes what the numbers mean: from there, 2 becomes a child of Series III and 3 becomes a child of that child. The two subseries and four files therefore go in under the series, although the second sheet has no row for it. The first load can be checked before the second is made.

##### Spreadsheet tasks

**Load 1**

| `res_uri` | `hierarchy` | `level` | `title` | `dates_label` | `begin` | `end` | `date_type` | `expression` | `cont_instance_type` | `type_1` | `indicator_1` | `type_2` | `indicator_2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Resource URI** | **Hierarchical Relationship** | **Description Level** | **Title** | **Date(1) Label** | **Date(1) Begin** | **Date(1) end** | **Date(1) Type** | **Date(1) expression** | **Container Instance Type** | **Top Container type** | **Top Container [indicator]** | **Child type** | **Child indicator** |
| /repositories/11/resources/13862 | 1 | series | Series III: Teaching Materials | creation | 1980 | 1995 | inclusive |   |   |   |   |   |   |

**Load 2**

| `res_uri` | `hierarchy` | `level` | `title` | `dates_label` | `begin` | `end` | `date_type` | `expression` | `cont_instance_type` | `type_1` | `indicator_1` | `type_2` | `indicator_2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Resource URI** | **Hierarchical Relationship** | **Description Level** | **Title** | **Date(1) Label** | **Date(1) Begin** | **Date(1) end** | **Date(1) Type** | **Date(1) expression** | **Container Instance Type** | **Top Container type** | **Top Container [indicator]** | **Child type** | **Child indicator** |
| /repositories/11/resources/13862 | 2 | subseries | Teaching diaries | creation | 1980 | 1995 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 3 | file | Keta school boys | creation | 1980 | 1995 | inclusive |   | Mixed Materials | Box | 3 | Folder | 1 |
| /repositories/11/resources/13862 | 3 | file | Nogokpo youth | creation | 1990 |   | single |   | Mixed Materials | Box | 3 | Folder | 2 |
| /repositories/11/resources/13862 | 2 | subseries | Comic books drafts | creation | 1990 | 1995 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 3 | file | Student artwork | creation | 1991 | 1994 | inclusive |   | Mixed Materials | Box | 3 | Folder | 3 |
| /repositories/11/resources/13862 | 3 | file | Adaemone nhoma lecture notes | creation | 1990 | 1995 | inclusive |   | Mixed Materials | Box | 3 | Folder | 4 |

##### ArchivesSpace tasks

After the first load, select Series III in the tree and load the second spreadsheet from there.

##### Load location

- Load 1: the Resource, or Series I or Series II, which places Series III beside it as a sibling.
- Load 2: Series III, selected after Load 1.

### Scenario 3: New records for an existing collection, loaded at several places

New records go in at three different existing places (the Resource, Series I, Series III). Both the multiple-load approach and the move-afterward approach apply here.

#### Background context

The new acquisition is an addition to the Rosina Offeibea papers, which are already in ArchivesSpace. Most of it is computer and audiovisual media, and a substantial part is further correspondence and teaching material. The archivist has decided to rearrange the correspondence series intellectually, so that the existing boxes and folders stay as they are in offsite storage. Incoming letters and Outgoing letters change from files to subseries, and a new Other letters subseries holds the correspondence from the acquisition. Series III gains a third subseries for the teaching material. The computer and audiovisual media form a new Series IV.

#### Overview of approach

The new records enter at three places: Series IV at the Resource, Other letters at Series I, and Course evaluation and student responses at Series III. Changing `Incoming letters` and `Outgoing letters` from files to subseries is done in ArchivesSpace itself, because the spreadsheet can only add records.

#### Goal

Records marked *existing* are already in ArchivesSpace; records marked *new* are added by spreadsheet.

```
Rosina Offeibea papers (Collection)                                                                    (existing)
├── Series I: Correspondence (series), 1968-1976                                                       (existing)
│   ├── Incoming letters (subseries), 1968-1974                                 [Box 1, Folder 1]      (existing, level changed)
│   ├── Outgoing letters (subseries), 1969-1976                                 [Box 1, Folder 2-4]    (existing, level changed)
│   └── Other letters (subseries), 1974-1976                                                           (new)
│       ├── Letters to and from children and grandchildren (file), 1974-1975    [Box 4, Folder 1]      (new)
│       └── Business correspondence (file), 1975-1976                           [Box 4, Folder 2]      (new)
├── Series II: Subject files (series), 1979-1982 and undated                                           (existing)
│   ├── Research topics (file), undated                                         [Box 2, Folder 1]      (existing)
│   └── Organizations and conferences (file), 1979-03-12                        [Box 2, Folder 2]      (existing)
├── Series III: Teaching Materials (series), 1980-1995                                                 (existing)
│   ├── Teaching diaries (subseries), 1980-1995                                                        (existing)
│   │   ├── Keta school boys (file), 1980-1995                                  [Box 3, Folder 1]      (existing)
│   │   └── Nogokpo youth (file), 1990                                          [Box 3, Folder 2]      (existing)
│   ├── Comic books drafts (subseries), 1990-1995                                                      (existing)
│   │   ├── Student artwork (file), 1991-1994                                   [Box 3, Folder 3]      (existing)
│   │   └── Adaemone nhoma lecture notes (file), 1990-1995                      [Box 3, Folder 4]      (existing)
│   └── Course evaluation and student responses (subseries), 1980-1990                                 (new)
│       ├── Koforidua Polytechnic (file), 1980-1989                             [Box 5, Folder 1]      (new)
│       └── University of Pantang (file), 1990                                  [Box 5, Folder 2]      (new)
└── Series IV: Computer and Audiovisual Media (series), 1995-2013 and undated                          (new)
    ├── Computer media and files (subseries), 2009 and undated                                         (new)
    │   ├── Computer media (file), 2009                                         [Box 6, Folder 1]      (new)
    │   └── Computer files (file), undated                                      [Box 6, Folder 2]      (new)
    └── Audiovisual materials (subseries), 1995-2013                                                   (new)
        ├── Audiocassettes (file), 1995, 2013                                                          (new)
        │   ├── Daily Graphic interview (item), 2013                            [Box 7, Folder 1]      (new)
        │   └── P&P recordings (item), 1995                                     [Box 7, Folder 2]      (new)
        └── Videocassettes (file), 1999-2005                                                           (new)
            ├── Akan drama episode (item), 1999                                 [Box 7, Folder 3]      (new)
            └── Cinematic Rosina (item), 2005                                   [Box 7, Folder 4]      (new)
```

#### Approach 1: One spreadsheet, then move two records in ArchivesSpace

##### How it works

All 17 rows go in one spreadsheet. Series IV and everything beneath it are numbered 1 to 4. *Other letters* and *Course evaluation and student responses* are numbered 1 as well, with their files at 2, so each loads as its own small tree directly under the Resource. Afterward, only those two subseries are moved, and their files move with them.

##### Spreadsheet tasks

| `res_uri` | `hierarchy` | `level` | `title` | `dates_label` | `begin` | `end` | `date_type` | `expression` | `cont_instance_type` | `type_1` | `indicator_1` | `type_2` | `indicator_2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Resource URI** | **Hierarchical Relationship** | **Description Level** | **Title** | **Date(1) Label** | **Date(1) Begin** | **Date(1) end** | **Date(1) Type** | **Date(1) expression** | **Container Instance Type** | **Top Container type** | **Top Container [indicator]** | **Child type** | **Child indicator** |
| /repositories/11/resources/13862 | 1 | series | Series IV: Computer and Audiovisual Media | creation | 1995 | 2013 | inclusive | 1995-2013 and undated |   |   |   |   |   |
| /repositories/11/resources/13862 | 2 | subseries | Computer media and files | creation | 2009 |   | inclusive | 2009 and undated |   |   |   |   |   |
| /repositories/11/resources/13862 | 3 | file | Computer media | creation | 2009 |   | single |   | Mixed Materials | Box | 6 | Folder | 1 |
| /repositories/11/resources/13862 | 3 | file | Computer files | creation |   |   | inclusive | undated | Mixed Materials | Box | 6 | Folder | 2 |
| /repositories/11/resources/13862 | 2 | subseries | Audiovisual materials | creation | 1995 | 2013 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 3 | file | Audiocassettes | creation | 1995 | 2013 | inclusive | 1995, 2013 |   |   |   |   |   |
| /repositories/11/resources/13862 | 4 | item | Daily Graphic interview | creation | 2013 |   | single |   | Mixed Materials | Box | 7 | Folder | 1 |
| /repositories/11/resources/13862 | 4 | item | P&P recordings | creation | 1995 |   | single |   | Mixed Materials | Box | 7 | Folder | 2 |
| /repositories/11/resources/13862 | 3 | file | Videocassettes | creation | 1999 | 2005 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 4 | item | Akan drama episode | creation | 1999 |   | single |   | Mixed Materials | Box | 7 | Folder | 3 |
| /repositories/11/resources/13862 | 4 | item | Cinematic Rosina | creation | 2005 |   | single |   | Mixed Materials | Box | 7 | Folder | 4 |
| /repositories/11/resources/13862 | 1 | subseries | Other letters | creation | 1974 | 1976 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 2 | file | Letters to and from children and grandchildren | creation | 1974 | 1975 | inclusive |   | Mixed Materials | Box | 4 | Folder | 1 |
| /repositories/11/resources/13862 | 2 | file | Business correspondence | creation | 1975 | 1976 | inclusive |   | Mixed Materials | Box | 4 | Folder | 2 |
| /repositories/11/resources/13862 | 1 | subseries | Course evaluation and student responses | creation | 1980 | 1990 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 2 | file | Koforidua Polytechnic | creation | 1980 | 1989 | inclusive |   | Mixed Materials | Box | 5 | Folder | 1 |
| /repositories/11/resources/13862 | 2 | file | University of Pantang | creation | 1990 |   | single |   | Mixed Materials | Box | 5 | Folder | 2 |

##### ArchivesSpace tasks

After loading the spreadsheet, use **Enable Reorder Mode** to move *Other letters*, with its two files, under Series I, and *Course evaluation and student responses*, with its two files, under Series III.

##### Load location

- the Resource, or
- Series I, Series II or Series III, which places the rows numbered 1 beside it as siblings.

#### Approach 2: Three spreadsheets, three loads

##### How it works

Each place where records enter gets its own spreadsheet and its own load: Series IV at the Resource, *Other letters* at Series I, and *Course evaluation and student responses* at Series III. Every number in a sheet is relative to the place where that sheet is loaded, so the subseries in Loads 2 and 3 are numbered 2 and their files 3. Each record goes straight into its final position.

##### Spreadsheet tasks

**Load 1**

| `res_uri` | `hierarchy` | `level` | `title` | `dates_label` | `begin` | `end` | `date_type` | `expression` | `cont_instance_type` | `type_1` | `indicator_1` | `type_2` | `indicator_2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Resource URI** | **Hierarchical Relationship** | **Description Level** | **Title** | **Date(1) Label** | **Date(1) Begin** | **Date(1) end** | **Date(1) Type** | **Date(1) expression** | **Container Instance Type** | **Top Container type** | **Top Container [indicator]** | **Child type** | **Child indicator** |
| /repositories/11/resources/13862 | 1 | series | Series IV: Computer and Audiovisual Media | creation | 1995 | 2013 | inclusive | 1995-2013 and undated |   |   |   |   |   |
| /repositories/11/resources/13862 | 2 | subseries | Computer media and files | creation | 2009 |   | inclusive | 2009 and undated |   |   |   |   |   |
| /repositories/11/resources/13862 | 3 | file | Computer media | creation | 2009 |   | single |   | Mixed Materials | Box | 6 | Folder | 1 |
| /repositories/11/resources/13862 | 3 | file | Computer files | creation |   |   | inclusive | undated | Mixed Materials | Box | 6 | Folder | 2 |
| /repositories/11/resources/13862 | 2 | subseries | Audiovisual materials | creation | 1995 | 2013 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 3 | file | Audiocassettes | creation | 1995 | 2013 | inclusive | 1995, 2013 |   |   |   |   |   |
| /repositories/11/resources/13862 | 4 | item | Daily Graphic interview | creation | 2013 |   | single |   | Mixed Materials | Box | 7 | Folder | 1 |
| /repositories/11/resources/13862 | 4 | item | P&P recordings | creation | 1995 |   | single |   | Mixed Materials | Box | 7 | Folder | 2 |
| /repositories/11/resources/13862 | 3 | file | Videocassettes | creation | 1999 | 2005 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 4 | item | Akan drama episode | creation | 1999 |   | single |   | Mixed Materials | Box | 7 | Folder | 3 |
| /repositories/11/resources/13862 | 4 | item | Cinematic Rosina | creation | 2005 |   | single |   | Mixed Materials | Box | 7 | Folder | 4 |

**Load 2**

| `res_uri` | `hierarchy` | `level` | `title` | `dates_label` | `begin` | `end` | `date_type` | `expression` | `cont_instance_type` | `type_1` | `indicator_1` | `type_2` | `indicator_2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Resource URI** | **Hierarchical Relationship** | **Description Level** | **Title** | **Date(1) Label** | **Date(1) Begin** | **Date(1) end** | **Date(1) Type** | **Date(1) expression** | **Container Instance Type** | **Top Container type** | **Top Container [indicator]** | **Child type** | **Child indicator** |
| /repositories/11/resources/13862 | 2 | subseries | Other letters | creation | 1974 | 1976 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 3 | file | Letters to and from children and grandchildren | creation | 1974 | 1975 | inclusive |   | Mixed Materials | Box | 4 | Folder | 1 |
| /repositories/11/resources/13862 | 3 | file | Business correspondence | creation | 1975 | 1976 | inclusive |   | Mixed Materials | Box | 4 | Folder | 2 |

**Load 3**

| `res_uri` | `hierarchy` | `level` | `title` | `dates_label` | `begin` | `end` | `date_type` | `expression` | `cont_instance_type` | `type_1` | `indicator_1` | `type_2` | `indicator_2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Resource URI** | **Hierarchical Relationship** | **Description Level** | **Title** | **Date(1) Label** | **Date(1) Begin** | **Date(1) end** | **Date(1) Type** | **Date(1) expression** | **Container Instance Type** | **Top Container type** | **Top Container [indicator]** | **Child type** | **Child indicator** |
| /repositories/11/resources/13862 | 2 | subseries | Course evaluation and student responses | creation | 1980 | 1990 | inclusive |   |   |   |   |   |   |
| /repositories/11/resources/13862 | 3 | file | Koforidua Polytechnic | creation | 1980 | 1989 | inclusive |   | Mixed Materials | Box | 5 | Folder | 1 |
| /repositories/11/resources/13862 | 3 | file | University of Pantang | creation | 1990 |   | single |   | Mixed Materials | Box | 5 | Folder | 2 |

##### ArchivesSpace tasks

After Load 1, select Series I in the tree and load the second spreadsheet from there. Then select Series III and load the third.

##### Load location

- Load 1: the Resource, or Series I, Series II or Series III, which places Series IV beside it as a sibling.
- Load 2: Series I.
- Load 3: Series III.
