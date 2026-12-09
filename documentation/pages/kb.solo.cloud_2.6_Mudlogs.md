# ROGII | Help Resources

Source: https://kb.solo.cloud/2.6+Mudlogs

# **MudLogs Overview**

Mudlogs can be loaded in the project for lateral wells only at this time. Most mudlog types are supported (.txt, .xls, .las, .xlsx, .xlsm), the most common including gamma, ROP, Total Gas, C1 - Cx, Lithology percentages, etc. For more information on streaming Mudlogs through WITSML, see [Section 3.12](/3.12+Streaming+WITSML).

A detailed description of importing mudlogs can be found in [Section 3.5](/3.5+Mudlogs). A detailed description of exporting logs can be found in [Section 4.6](/4.6+Logs).

**Display options:** Mudlogs are displayed in the horizontal track, and can be placed along the well trajectory in the geosteering cross section.  
![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1185874310/image2023-1-6_10-21-26.png?version=1&modificationDate=1673025688102&cacheVersion=1&api=v2&width=500&height=246)

---

# **The Mudlog Format Tab**

The **Mudlog Format** tab becomes active when a mudlog is selected in the [Object Tree](/1.1+Object+Tree).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1185874310/image2023-1-6_10-14-26.png?version=1&modificationDate=1673025268458&cacheVersion=1&api=v2&width=720&height=114)

**Channel****Format**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1185874310/image2020-9-8_13-50-48.png?version=1&modificationDate=1599594649246&cacheVersion=1&api=v2)

****Solid Color:****Use to select the color of the illustrated lithology.   **Pattern:** Use to select a pattern to fill the lithology **Arrow left/right:** Use to pan between active lithologies.   
**Push down/Push up:** Used to select the order the active lithology is displayed in the mudlog.   
**Exclude:**Removes all data associated with the active lithology from the mudlog.

**Data**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1185874310/mudlog%20spreadsheet.png?version=1&modificationDate=1551825127670&cacheVersion=1&api=v2&width=89&height=95)

**Mudlog spreadsheet:** Access the raw data associated with the mudlog. See below for further details.

**Display Along Horizontal Track**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1185874310/mudlog%20format%20range.png?version=1&modificationDate=1551825264559&cacheVersion=1&api=v2&width=162&height=96)

**This section controls the mudlog's track display.**Set the upper and lower limits of the lithology abundance. Typically reported 0 - 100 as a percentage.  
**Reset min/max:** returns the display range back to 0 - 100.

**Cross-Section Display**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1185874310/image2023-1-6_10-17-7.png?version=1&modificationDate=1673025428936&cacheVersion=1&api=v2)

This section allows for the mudlog to be displayed along your wellbore trajectory in cross-section.  
**Above/Below:** Choose to display the mudlog above or below your well trajectory.****Width:**** Use the slider to change the width of the mudlog along the trajectory.

**Display MD range**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1185874310/Display%20MD%20range.png?version=1&modificationDate=1551390479219&cacheVersion=1&api=v2&width=122&height=98)

**This section is for restricting which segments of the log are visible.****Min:** Set the lower boundary of displayed log.  
**Max:** Set the upper boundary of displayed log.  
**Reset MD range:** Reset to original settings.

---

# **Mudlog Defaults**

Upon creating a mudlog with the different gas components (ex C1-Cx). Users are presented with a set of default colors.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1185874310/image2020-11-26_10-58-49.png?version=1&modificationDate=1606413531239&cacheVersion=1&api=v2&width=100&height=147)

# **Mudlog Spreadsheet**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1185874310/mudlog%20spreadsheet%20example.png?version=1&modificationDate=1551826043062&cacheVersion=1&api=v2&width=429&height=249)

  

The Mudlog spreadsheet contains all the data pertaining to the selected mudlog.

* Rows can be deleted or created within the spreadsheet.
* Values can be copy and pasted into the columns.
* The MD and log values can be manually entered or altered.

  If you increase one lithology, you should decrease another if it is depicting a percentage or ratio.