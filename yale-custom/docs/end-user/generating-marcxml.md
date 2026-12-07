# Generate draft MARCXML with Yale Custom 2.0

This action drafts a collection-level catalog record from the finding aid, as a starting point for cataloging. Select a Yale Custom 2.0 CSV or an EAD2002 or EAD3 export and run **Generate MARCXML**, then read the report. If nothing blocks the run, open `<name>-marcxml.xml` beside the input. If something does, that file holds a notice that preparation stopped.

The draft describes the collection as a whole. From a CSV, the collection name and call number are required. A flattened CSV can also supply the bibliographic and finding aid identifiers, collection notes, creators, and typed subject subdivisions for a fuller draft. For a recognized Beinecke or Divinity repository, barcoded top containers can supply holdings as well, so when holdings matter, work from the exported EAD or a CSV that keeps those columns.

Before cataloging, review the title and dates (245), the extent (300), the notes and the access points. From a CSV, collection dates, extent and language are omitted from the draft when the sheet has none; a zero extent or an undetermined language is kept when you supply it explicitly. Each missing source field is listed in the report. ArchivesSpace modification times and location details held only in the database are unavailable from the sheet.
