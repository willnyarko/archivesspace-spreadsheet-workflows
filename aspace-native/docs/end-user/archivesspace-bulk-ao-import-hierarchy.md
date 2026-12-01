# Place new records with the ASpace native hierarchy column

- **Owner:** Will Nyarko
- **Date(s):**
  - Created: 2026-11-01
  - Updated: 2026-11-04
- **Description:** How the load location and the hierarchy value place new archival objects in a Resource, shown through three outcomes.
- **Status:**
  - State: draft
  - Visibility: internal

## Choose the loading location

A spreadsheet adds one archival object per row to an existing Resource. Think of **Add Child** and **Add Sibling** in the staff interface. Select *Correspondence* in the tree. A first row with `hierarchy = 2` goes under Correspondence as its child. A first row with `hierarchy = 1` goes beside Correspondence as a sibling. At the Resource itself, start with 1 to place the first record directly under it.

For the rows that follow, read down the sheet. With Correspondence selected, a sequence of `1, 2, 2` adds a sibling of Correspondence and two children of that new sibling. In a sequence of `2, 1`, the first row becomes a child of Correspondence and the second shares Correspondence’s parent. A number may rise by one at a time or drop several levels.

Use `level` for the kind of record, such as series or file. Use `hierarchy` and row order for its position in the intellectual arrangement. Use the container columns for its physical housing. One file-level record may describe several folders.

1. Identify the parent you want the audience to see in the finding aid.
2. Open the intended Resource or component in **Edit**. Check the highlighted row and the address. A [selected Resource](../assets/select-resource-component.jpeg) ends in `#tree::resource_[ID]`. A [selected component](../assets/select-lower-component.jpeg) ends in `#tree::archival_object_[ID]`.
3. Choose **Load via Spreadsheet** at that location. Use **Only validate** on the sheet there. After loading, read the row messages and expand the intended parent in the Resource tree. Check the titles beneath it and the order of its children. A completed job can still place valid rows under a different parent than you intended. The native loader creates additional objects each time successfully loaded rows are submitted.

The scenarios below show a new collection, an addition in one place and an addition in several places. Compare more than one way to reach the same intended arrangement.

## Scenarios

### Scenario 1: New Records for New Collection

#### Background context

The **Rosina Offeibea papers** is a *new collection*, by which we mean that it is not yet a fully published collection in ArchivesSpace. The processing archivist and/or archives assistant have arranged and described it enough, and are ready to bring this new collection into ArchivesSpace.

#### Overview of approach

Because this is a new collection and there is no component beyond the resource component itself, we will need just one load location and one spreadsheet. Because there is no archival object we will use "1" for each of the series-level AO `hierarchy` columns. The 'files' will be 2s. A single row can be used for the title split across three folders in the first box. There is no need to create three different file-level AO rows to represent the three folders for that title.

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

The collection is arranged in two series: `Correspondence` and `Subject files`. It has a total of **2 boxes** containing **6 folders**. `Box 1` contains **4 folders** across **2 titles**: `Incoming letters` and `Outgoing letters`. `Box 2` has **2 folders** for **2 titles**: `Research topics` and `Organizations and conferences`, each folder mapping to exactly one title. Each of these AOs also has date metadata in various forms: each series AO and a couple of file-level AOs show a `YYYY-YYYY` year-as-date range, one file-level AO shows a `YYYY-MM-DD` certainty, and the remaining file-level AO has defined uncertainty in the form of "undated." 

#### ArchivesSpace tasks

They take care of the initial ArchivesSpace requirement by creating the Resource record and filling the record out with minimal collection-level metadata:

- **Title:** Rosina Offeibea papers
- **Level of Description:** Collection
- **Identifier (Call number):** ROSINA-SYN-001-2026
- **EAD ID:** beinecke.rosina
- **Resource URI:** /repositories/11/resources/13862

#### Spreadsheet tasks

The hierarchy columns will start at `1` for all series and be `2` for all the files:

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

- (1) the Resource.

### Scenario 2: New Records for Existing Collection Going in at One Place

#### Background context

A staff member recently ran into some unprocessed material which happens to be related to the Offeibea collection. Fortunately, all the material will fall neatly under a new series. The archives assistant for this work has noticed that the series two's date shows just "1979-1982" even though "Research topics" is "undated". This is not something that needs the spreadsheet even as preparations are being made to use the spreadsheet for the bulk importation.

#### Overview of approach

The update for series two AO is simple: put "1979-1982 and undated" in the `Date Expression` field. All the new records for series three go in at a 'single' place. By the end, the record hierarchy should look like below.

#### Goal

```
Rosina Offeibea papers (Collection)                                               (must already be in ArchivesSpace)
├── Series I: Correspondence (series), 1968-1976                                  (must already be in ArchivesSpace)
│   ├── Incoming letters (file), 1968-1974                   [Box 1, Folder 1]    (must already be in ArchivesSpace)
│   └── Outgoing letters (file), 1969-1976                   [Box 1, Folder 2-4]  (must already be in ArchivesSpace)
├── Series II: Subject files (series), 1979-1982 and undated                      (must already be in ArchivesSpace, including date expression update)
│   ├── Research topics (file), undated                      [Box 2, Folder 1]    (must already be in ArchivesSpace)
│   └── Organizations and conferences (file), 1979-03-12     [Box 2, Folder 2]    (must already be in ArchivesSpace)
└── Series III: Teaching Materials (series), 1980-1995                            (new)
    ├── Teaching diaries (subseries), 1980-1995                                   (new)
    │   ├── Keta school boys (file), 1980-1995               [Box 3, Folder 1]    (new)
    │   └── Nogokpo youth (file), 1990                       [Box 3, Folder 2]    (new)
    └── Comic books drafts (subseries), 1990-1995                                 (new)
        ├── Student artwork (file), 1991-1994                [Box 3, Folder 3]    (new)
        └── Adaemone nhoma lecture notes (file), 1990-1995   [Box 3, Folder 4]    (new)
```

#### Approach 1: One spreadsheet, one load

##### Overview of approach

Series III is described entirely in the spreadsheet. The hierarchy column numbers will do the arranging of the archival objects: 1 for the series, 2 for each subseries, 3 for each file. Load the sheet at the Resource and the whole of Series III appears in ArchivesSpace already nested.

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

- (1) the Resource, or
- (2) an existing series (Series I or Series II).

#### Approach 2: One spreadsheet, then move records in ArchivesSpace

##### Overview of approach

One spreadsheet holds seven rows for Series III, but every row will have a `hierarchy` value of 1. Loading this at the Resource location will place all the seven records at the same level, directly under the Resource. The nesting will be accomplished by using the `Reorder` button to move the archival objects around. This route keeps spreadsheet decisions to make about hierarchy and nesting easy, letting ArchivesSpace be the place to handle AOs in the hierarchical tree.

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

- (1) the Resource, or
- (2) an existing series (Series I or Series II).

#### Approach 3: More than one spreadsheet

##### Overview of approach

This involves 2 spreadsheets: the first adds the series on its own. Once Series III exists in ArchivesSpace, it can serve as the load location for a second sheet, and that changes what the numbers mean: from there, 2 is a child of Series III and 3 is a child of that child. The two subseries and four files therefore go in under the series without the sheet ever mentioning it. Between the two loads there is a point at which the first result can be checked before the rest is added.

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

- (1) the Resource, or
- (2) an existing series (Series I or Series II).
- (3) Load 2 location: Series III, selected after Load 1.

### Scenario 3: New Records for Existing Collection Going in at More than One Place

New records go in at three different existing places at once (the Resource, Series I, Series III). This is where the multiple-loads route and the move-afterward route both apply.

The new acquisition for Rosina Offeibea is an addition to a collection that is already in ArchivesSpace. It mostly consists of computer and audiovisual media, but a sizeable chunk of it contains more correspondence and teaching related material. The archivist has decided and it has been approved by their supervisor that the correspondence series be intellectually rearranged in a manner that doesn't require recalling physical containers from offsite storage in order to rebox and refolder to fit the new materials received. Instead of file-level under correspondence, incoming and outgoing letters will become subseries to allow for an "other letters" subseries to enclose the correspondence-like part of the new acquisition. For series three, it will be an easy add of a new subseries in addition to the two that already were present. The computer and audiovisual media, which make up most of the acquisition, will form a new series four. 

#### Overview of approach

The new records enter at three places: Series IV at the Resource, Other letters at Series I, and Course evaluation and student responses at Series III. Changing `Incoming letters` and `Outgoing letters` from files to subseries is done in ArchivesSpace itself, because the spreadsheet can only add records.

#### Goal

```
Rosina Offeibea papers (Collection)                                                                  (must already be in ArchivesSpace)
├── Series I: Correspondence (series), 1968-1976                                                     (must already be in ArchivesSpace)
│   ├── Incoming letters (subseries), 1968-1974                                 [Box 1, Folder 1]    (must already be in ArchivesSpace, including level update)
│   ├── Outgoing letters (subseries), 1969-1976                                 [Box 1, Folder 2-4]  (must already be in ArchivesSpace, including level update)
│   └── Other letters (subseries), 1974-1976                                                         (new)
│       ├── Letters to and from children and grandchildren (file), 1974-1975    [Box 4, Folder 1]    (new)
│       └── Business correspondence (file), 1975-1976                           [Box 4, Folder 2]    (new)
├── Series II: Subject files (series), 1979-1982 and undated                                         (must already be in ArchivesSpace)
│   ├── Research topics (file), undated                                         [Box 2, Folder 1]    (must already be in ArchivesSpace)
│   └── Organizations and conferences (file), 1979-03-12                        [Box 2, Folder 2]    (must already be in ArchivesSpace)
├── Series III: Teaching Materials (series), 1980-1995                                               (must already be in ArchivesSpace)
│   ├── Teaching diaries (subseries), 1980-1995                                                      (must already be in ArchivesSpace)
│   │   ├── Keta school boys (file), 1980-1995                                  [Box 3, Folder 1]    (must already be in ArchivesSpace)
│   │   └── Nogokpo youth (file), 1990                                          [Box 3, Folder 2]    (must already be in ArchivesSpace)
│   ├── Comic books drafts (subseries), 1990-1995                                                    (must already be in ArchivesSpace)
│   │   ├── Student artwork (file), 1991-1994                                   [Box 3, Folder 3]    (must already be in ArchivesSpace)
│   │   └── Adaemone nhoma lecture notes (file), 1990-1995                      [Box 3, Folder 4]    (must already be in ArchivesSpace)
│   └── Course evaluation and student responses (subseries), 1980-1990                               (new)
│       ├── Koforidua Polytechnic (file), 1980-1989                             [Box 5, Folder 1]    (new)
│       └── University of Pantang (file), 1990                                  [Box 5, Folder 2]    (new)
└── Series IV: Computer and Audiovisual Media (series), 1995-2013 and undated                        (new)
    ├── Computer media and files (subseries), 2009 and undated                                       (new)
    │   ├── Computer media (file), 2009                                         [Box 6, Folder 1]    (new)
    │   └── Computer files (file), undated                                      [Box 6, Folder 2]    (new)
    └── Audiovisual materials (subseries), 1995-2013                                                 (new)
        ├── Audiocassettes (file), 1995, 2013                                                        (new)
        │   ├── Daily Graphic interview (item), 2013                            [Box 7, Folder 1]    (new)
        │   └── P&P recordings (item), 1995                                     [Box 7, Folder 2]    (new)
        └── Videocassettes (file), 1999-2005                                                         (new)
            ├── Akan drama episode (item), 1999                                 [Box 7, Folder 3]    (new)
            └── Cinematic Rosina (item), 2005                                   [Box 7, Folder 4]    (new)
```

#### Approach 1: One spreadsheet, then move two records in ArchivesSpace

##### Overview of approach

One spreadsheet carries all 17 rows. Series IV and everything beneath it are numbered 1 to 4. Other letters and Course evaluation and student responses are numbered 1 as well, with their files at 2, so each arrives as its own small tree directly under the Resource. Only those two subseries need to travel afterward, and their files go along with them.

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

After loading the spreadsheet, use the `Reorder` button to move Other letters, with its two files, under Series I, and Course evaluation and student responses, with its two files, under Series III.

##### Load location

- (1) the Resource, or
- (2) an existing series (Series I, Series II, or Series III).

#### Approach 2: Three spreadsheets, three loads

##### Overview of approach

Each place where records enter gets its own spreadsheet and its own load: Series IV at the Resource, Other letters at Series I, and Course evaluation and student responses at Series III. Every number in a sheet is relative to the place where that sheet is loaded, so the subseries in Loads 2 and 3 are numbered 2 and their files 3. The records land in their final positions and nothing is moved afterward.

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

- (1) Load 1: the Resource, or an existing series (Series I, Series II, or Series III).
- (2) Load 2: Series I.
- (3) Load 3: Series III.
