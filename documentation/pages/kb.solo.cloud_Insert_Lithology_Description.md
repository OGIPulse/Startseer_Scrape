# ROGII | Help Resources

Source: https://kb.solo.cloud/Insert+Lithology+Description

[TLog /](/TLog) [TLog Manual /](/TLog+Manual) [Log Configuration](/Log+Configuration)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Insert Lithology Description

To insert Lithology Descriptions double-click in the Lithology Description track to bring up the *Add Lithology Description* menu, type in the descriptions, and then select *SAVE AND CLOSE*.

In order to automatically add depth ranges to the descriptions, select *AUTO ADD DEPTH* in *TEMPLATE MANAGEMENT* for the LITHOLOGY DESCRIPTIONS track (just left click on the header to enter TEMPLATE MANAGEMENT). Click *SAVE AND ADD* to increment the depth in the description automatically, which will leave the Lithology Description menu open to insert the next description. Select *SAVE AND CLOSE* in order to save the description and close the menu.

An easy way to COPY a lithology description is to select the arrow in the Toolbar, then select the LITH DESCRIPTION to copy with the cursor, hold down the CTRL key and just drag the LITH DESCRIPTION to where it should be copied.

Another method to copy and paste text in the LITH DESCRIPTION menu is to first highlight the text to copy, then select *CTRL-C* to copy the text and select *CTRL-V* to paste the text back into the menu.

In order to move the lithology descriptions, just select the pointer from the menu bar in TLog, and then the description can be positioned up or down in the LITHOLOGY DESCRIPTION track.

## Spreadsheet for Lithology Descriptions

*Available from TLog 26.5.0*

The Lithology Descriptions spreadsheet shows every description in a Lithology Description track as a table. Use it to review, edit and clean up descriptions without scrolling through the log, which helps most on long wells with many entries.

When you select a row in the spreadsheet, the matching description is also selected in the track. When you select a description in the track, its row is highlighted in the spreadsheet. Also when clicking to any row, the TLog file will automictically jump to the depth where the description’s depth is.

### Open the spreadsheet

1. Open the project that has the Lithology Descriptions track.
2. Right-click the Lithology Descriptions track header and select *Lithology Descriptions Table*…(or use the *Descriptions Table* button in the ribbon).

![image-20261010-193641.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118375526/image-20261010-193641.png?version=1&modificationDate=1791661004979&cacheVersion=1&api=v2&width=760&height=302)

3. The spreadsheet opens with one row per description, in depth order.

![image-20261010-194427.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118375526/image-20261010-194427.png?version=1&modificationDate=1791661469847&cacheVersion=1&api=v2&width=760&height=420)

### Spreadsheet icons

1. Track: choose which track to show lithology descriptions.
2. Search for descriptions. A search bar with options will opened.
3. Translate all descriptions. Toggle this icon to display all the descriptions in translated-full text mode
4. Translate of the selected description: showing the translation of only selected row
5. Import description from a file
6. Export current descriptions to a file.
7. Settings
8. Help: animated guides on how to use this spreadsheet

![image-20261010-220551.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118375526/image-20261010-220551.png?version=1&modificationDate=1791669955049&cacheVersion=1&api=v2&width=69&height=305)

### Spreadsheet columns

| Column | Description |
| --- | --- |
| Depth | Depth range of the description |
| Description | Description text as it appears on the track |

![image-20261010-205109.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118375526/image-20261010-205109.png?version=1&modificationDate=1791665472822&cacheVersion=1&api=v2&width=670&height=95)

Note: the visibility icon with the number at the bottom shows the description visibility track size

### Edit a description

Double click on Depth or Description text to edit its content/value. Or right click and choose “Edit description…“

![image-20261010-210316.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118375526/image-20261010-210316.png?version=1&modificationDate=1791666199833&cacheVersion=1&api=v2&width=352&height=299)

### Add a description

1. Right-click a row and select *INSERT ROW* ABOVE or *INSERT ROW BELOW*.
2. Enter the depth range and the description text.
3. The new description appears on the track at that depth.

### Delete several descriptions at once

1. Select the rows to delete. Hold *CTRL* to pick individual rows, or *SHIFT* to pick a range.
2. Press *DELETE* or right click and select *DELETE ROW(s)*.

> **Note:** This can be undone (CTRL+Z)

### Hide a description from the track

To keep a description in the project without showing it on the log, adjust its **Visible**. Hidden descriptions stay in the spreadsheet and can be shown again at any time.

![image-20261010-211605.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118375526/image-20261010-211605.png?version=1&modificationDate=1791666969739&cacheVersion=1&api=v2&width=760&height=470)

### Search descriptions

Hit the search icon of the left side to open the search box.

Type a word or phrase in the **Search** box at the top of the spreadsheet. Only rows containing that text are listed. Search by depth range also available.  
Hit “Reset” to clear all the parameters.

![image-20261010-212353.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118375526/image-20261010-212353.png?version=1&modificationDate=1791667436461&cacheVersion=1&api=v2&width=717&height=348)

### Tips

* Use search together with multi-select to find and delete all descriptions containing a specific term.
* Check the expanded abbreviations column before printing or exporting a report to make sure your abbreviations are read correctly.
* Moving descriptions directly on the track (with the pointer) and copying with *CTRL* + drag still work as before.