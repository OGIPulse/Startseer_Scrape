# ROGII | Help Resources

Source: https://kb.solo.cloud/Modifying+Curve+Data.

[TLog /](/TLog) [TLog Manual /](/TLog+Manual) [Log Configuration](/Log+Configuration)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Modifying Curve Data.

Once the curve data has been imported in TLog, it can easily be edited if necessary, using either a spreadsheet style *Curve Data Editor*, where actual values can be entered manually, or using the curve editing tool to draw over the questionable curve data.

## Changing Scales in Curve Tracks

When data is first imported into TLog, the curve scale is automatically set for the largest value in the data set via auto-scaling. In order to change the default scale, just right-click in the track that you wish to change the scale and select *ADJUST SCALE* from the menu, for the particular curve scale you would like to modify. A separate scale can be set for each curve in the track.

In order to DELETE a particular scale change you’ve made, just double-click on the scale change and then select DELETE from the menu that appears.

By default, TLog displays auto-scales every 200’ on the log, if you would like to disable this feature in order to just display manually entered scale changes; just select *HIDE AUTO SCALE CHANGES* in *TEMPLATE MANAGEMENT*. (Remember, you can access *TEMPLATE MANAGEMENT* by just left-clicking on a header in the log.)

The total gas and chromatograph curves are linked by default. The chromatograph values for C1 thru C4 in PPM, are automatically assigned values 100x the total gas values in Units. In order to disable this feature, from within *TEMPLATE MANGEMENT*, unselect the box labeled *LINK SCALES*. This causes the chromatograph values to auto-scale to the largest value in each curve. Also, when *LINK SCALES* is disabled, each chromatograph curve can be edited independently from each other and the total gas curve.

## Changing the Current Displayed Depth

In order to display a specific depth on the log, either use the scroll bar located on the far right side of the TLog window, or select *GOTO DEPTH (CTRL-G)* from the *VIEW* menu, and type in the desired depth to view.

## Changing Curve Values using the Curve Data Editor

The *Curve Data Editor* tool (Figurebelow) can be accessed by selecting *EDIT -> CURVE DATA TABLE*, from the menu bar. Once the menu appears, just double-click on the item to change and type in the appropriate curve data value(s). When curve values are edited in this manner, other curve values, such as chromatograph curves, are not affected. You may also change the order of the columns by dragging and dropping the column headers.

If there are duplicate records (i.e. duplicate measured depth records), they can be deleted by first highlighting the duplicate record(s) and then selecting *EDIT -> DELETE SELECTED ROW(S)*. You may also repair any depth based data by selecting *DEBUG -> DATA -> REPAIR DEPTH-BASED DATA.*

![image-20260506-114846.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118080632/image-20260506-114846.png?version=1&modificationDate=1778068128906&cacheVersion=1&api=v2&width=760&height=466)

## Changing Curves using the Curve Editor Drawing Tool

The Curve Editor Drawing tool can be accessed by either selecting the pencil icon from the Toolbar (Figure below), or right clicking in the appropriate track and selecting *EDIT CURVE DATA* from the menu and then selecting appropriate curve from the drop-down menu.

Once the pencil appears in place of the mouse cursor, just place it over the questionable curve data to modify and hold down the left mouse button and edit the curve. In order to UNDO the new curve data just edited, just select *CTRL-Z* with your keyboard. The original curve data is always displayed as lighter lines, however these lines will **not** appear on the final hard copy or digital copy of the log.

Also, the lighter lines representing the original data are **not** displayed on the viewer only versions of TLog and do **not** appear on hard copies, digital images of the log, such as PDFs, TIFFs or PNGs, or the LAS exports of the log data.

![image-20260506-115032.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118080632/image-20260506-115032.png?version=1&modificationDate=1778068234036&cacheVersion=1&api=v2&width=346&height=256)

In order to edit more than one section of curve data at a time, just click on the pencil icon twice until a lock shows up above the pencil to indicate that curve-editing feature can be used for editing 15 multiple sections of curve data. In order to exit the curve-editing feature, just select a different tool on the toolbar.

When the total gas curve is edited and the chromatograph scales are linked, the chromatograph data will retain their original proportions throughout the edited section of curve data (Figure 3 below). The original total gas and chromatograph curve values appear much lighter than the newly edited curves.

![6df86765-2d5e-4eed-925a-895e847a98d1-20260506-115357.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118080632/6df86765-2d5e-4eed-925a-895e847a98d1-20260506-115357.png?version=1&modificationDate=1778068451202&cacheVersion=1&api=v2&width=512&height=159)