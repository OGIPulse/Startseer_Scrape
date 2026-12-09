# ROGII | Help Resources

Source: https://kb.solo.cloud/5.5+Image+Log+Interpretation

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [5. Modes & Modules](/5.+Modes+Modules)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

5.5 Image Log Interpretation

# **Getting Started**

The Image Log Interpretation module can be used to interpret image log signatures (smiles and frowns) to determine actual and apparent bed dip. Image logs can be [imported from LAS or DLIS](/3.9+Image+logs) files or streamed in real-time using [WITSML](/3.12+Streaming+WITSML).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009320011/ImageLog.png?version=1&modificationDate=1544028580142&cacheVersion=1&api=v2)

For more information on Image Logs:

* [Image Log Display Options](/2.11+Image+Logs)
* [Image Log Import](/3.9+Image+logs)
* [Dynamic Image Logs](/2.16+Dynamic+Image+Log)

  

---

# **Image Log Interpretation Toolbar**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009320011/image2020-9-9_16-43-25.png?version=1&modificationDate=1599691407014&cacheVersion=1&api=v2)

**Investigation depth:** Investigation depth is tool specific and needs to be verified with the vendor. (see below for common depths of investigation) **Hole diameter:**Diameter of the wellbore where image log is recorded.

---

---

# **Interpreting Image Logs**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009320011/image2019-8-1_10-52-23.png?version=1&modificationDate=1564674745056&cacheVersion=1&api=v2&width=762&height=400)

**************Step 1**************: Enter Image Log Interpretation Mode.  
Once the Image Log Interpretation Mode is active, StarSteer automatically creates an active Topset in the object tree under the current active lateral well. This topset will serve to contain the image log interpretation tops created. If multiple sets are necessary, a new topset can be created in the active well and be set to "active" but double clicking or right click→Set active.

**************Step 2**************: Set Parameters.  
Set both the investigation depth and the hole diameter to ensure that the data is displayed properly and dips are calculated appropriately.

**************Step 3**************: Image Log Topset.  
"Topset1" is automatically created. It can be renamed. Each individual top that is interpreted (see Step 4) will appear as a top object here and can be toggled on/off, copy/pasted and deleted.

**************Step 4/5**************: Interpreting Image Log.  
When Image Log Interpretation Mode is active a new cursor icon appears when hovering the mouse over the image log in the horizontal track. At any time, the user can click to create a top (at first a vertical line on the log will appear). Each top has 2 nodes that can be moved side to side and up/down in order to match the signature that is present on the image log. When hovering the mouse over the top line (not nodes), a double-sided arrow appears that allows the entire top to be shifted left and ride (set at a different MD). While interpreting the image log a bed dip stick is plotted on the wellbore illustrating the bedding planes. (Step 5).

**************Step 6**************: Status Bar.  
While interpreting the image log, the status bar at the bottom shows the associated **True Dip** (the dip that is measured by the image tool), **True Azimuth**(the azimuth of the image tool), and the **Geosteering Dip** (value at which the top intersect the trajectory based on the Vertical Section Azimuth of the parent well; known also as the Apparent dip). The Geosteering Dip is represented by a bed dip stick in the cross section when the parent topset is enabled.

# **Image Log Interpretation Tutorial Video**

# **Your browser does not support the HTML5 video element**