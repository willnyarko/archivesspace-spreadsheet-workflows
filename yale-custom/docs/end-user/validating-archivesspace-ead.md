# Preview the Yale Custom 2.0 finding aid tree

With the tree preview, you can examine the hierarchy of a finding aid before anything reaches ArchivesSpace. Select a Yale Custom 2.0 CSV, a prepared import EAD, or an EAD2002 or EAD3 export, and run **Preview finding aid tree**. The action checks the source and opens `<name>-tree.html`. If there is a blocking problem, the report opens in place of a tree.

Click any component with children to expand or collapse it. The tree matches the hierarchy as entered, with titles, dates, identifiers and containers. A CSV or an exported EAD can also show barcodes and locations; the prepared import EAD leaves them out. If your reprocessing work needs to reconnect an existing box, keep its barcode and location to hand so you can compare them with the top container record after import. An unusual order of levels, flagged in the report, remains as entered in the tree so you can inspect it.

To review an import, expand the top-level components of the prepared EAD. If a child appears under the wrong parent, correct its Level number or the row order in the CSV, generate the EAD again, and preview it again.

The two actions work as a pair. **Generate EAD for ArchivesSpace import** runs the formal schema and local rule checks. **Preview finding aid tree**, run on the XML it produces, is where you decide whether the description and arrangement match the finding aid you intended.
