# ROGII | Help Resources

Source: https://kb.solo.cloud/2.4+Typewell

# **Typewell Overview**

A **typewell** is an offsetting well which is used as a reference while geosteering the active lateral well. It is most commonly a vertical well, though it can also be deviated or horizontal (see [Pseudo Typelog](/6.1+Pseudo+Typewell)). For more information on Importing typewells see [Section 3.3](/3.3+Typewell). For more information on exporting interpretations see [Section 4.1](/4.1+Lateral+Wells).

The Typewell tab in the [object tree](/1.1+Object+Tree) is where the data pertaining to the typewell(s) is stored. Data commonly associated with typewells includes logs and formation tops.  

**Display Options:** Typewells can be displayed in the [Geosteering Cross-section](/1.2+Windows#GeosteeringWindow), [Map View](/1.2+Windows#MapView) and [3D View](/1.2+Windows#3DView).

---

# **The Well Format Tab**

The **Well Format** tab becomes active when the typewell is selected in the Object Tree. This format tab contains options to modify the following:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413597800/image2023-3-13_8-9-51.png?version=1&modificationDate=1678716591994&cacheVersion=1&api=v2&width=470&height=130)

**Line**: Change the color of the well trajectory line.  
**Survey Points**: Toggle survey points on or off. Change the style of the Survey Points along the well trajectory.  
**Hide line in X-section**: Toggle on to hide the trajectory in the x-section window.  
**Label:**Add or remove the well trajectory label in the Geosteering Window and the Map View.  
**Text Size:** Change the text size on the well trajectory label.  
**Well trajectory:** View and edit the well trajectory data directly from a spreadsheet.

---

**The Vertical Track**

The Typewell is displayed on the vertical track when in [Geosteering](https://kb.solo.cloud/5.2+Geosteering) Mode.  Typewell Headers **(1)** are displayed at the top for better log sorting.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413597800/image2022-4-21_11-59-17.png?version=1&modificationDate=1650563959038&cacheVersion=1&api=v2&width=350&height=723)

---

# **Well Trajectory Spreadsheet**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413597800/image2020-9-8_10-51-55.png?version=1&modificationDate=1599583917132&cacheVersion=1&api=v2&width=1162&height=249)

The spreadsheet can be accessed by right-clicking the typewell in the object tree, or by selecting Well Trajectory from the [Well Format tab](/2.4+Typewell#id-2.4Typewell-spreadsheet) as described above.

The Well Trajectory spreadsheet contains all the data pertaining to the well's directional survey and coordinates. The MD, INCL and AZIM data is auto-populated when the survey is imported; the remaining fields, including TVD, are auto-calculated.    
Rows can be added or removed by right-clicking in the spreadsheet. The MD, INCL, AZIM, TVD, N/S and E/W values can be edited directly in the spreadsheet.

Surface location coordinates for the well can be added in the Xsrf and Ysrf fields. These values must be UTM coordinates.

Convergence angle is the angle between True North and Grid North at the surface location. StarSteer uses Grid North, therefore a convergence angle is necessary only if the imported data was recorded in Truth North. This data can often be found in the well header.

StarSteer does not require a typewell trajectory. If no trajectory is added, StarSteer assumes a vertical well. However, if no trajectory is added, the well will not display in the cross-section or in the 3D view. To display a vertical well in the cross-section/3D view, simply add a row to the trajectory spreadsheet with the MD set to the depth of the typewell and the INCL and AZIM as 0.