# ROGII | Help Resources

Source: https://kb.solo.cloud/2.3+Interpretation

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [2. Objects](/2.+Objects)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

2.3 Interpretation

# **Interpretation Overview**

The **interpretation** is a geosteering interpretation for the associated lateral well. Each lateral well can have multiple interpretations.  Interpretation is now endless.  
Data commonly associated with Interpretations include formation [horizons](/2.7+Horizons), [faults](/2.8+Faults), [dynamic logs](/2.15+Dynamic+Log), and [dynamic image logs](/2.16+Dynamic+Image+Log).  For more information on Importing Interpretations see [Section 3.7](/3.7+Interpretations). For more information on exporting interpretations see [Section 4.3](/4.3+Interpretations).

**Display Options:** Interpretations can be displayed in the [Geosteering Cross-section](/1.2+Windows#GeosteeringWindow), [Map View](/1.2+Windows#MapView) and [3D View](/1.2+Windows#3DView).

![Interpretation Overview_1.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2312699992/Interpretation%20Overview_1.png?version=1&modificationDate=1758144209886&cacheVersion=1&api=v2&width=240&height=233)

---

# **Endless Interpretation**

Interpretations go beyond the last survey point giving you the flexibility to plan and change structure for the future.

* Interpretation segments are always tied to MD values. If you have a bit projection, or an extension to a target line or a well plan, it will be tied to that extension. Otherwise, it will be extended in the vector of the last survey point.
* Dynamic logs for can be used for pre-job modeling and while drilling estimations ahead of the bit. Dynamic logs are now displayed for any extension (to a target line or a well plan).
* Be aware, once edited in StarSteer 2022.3 and later, the interpretation will be updated to a new format and will not be visible in earlier versions of StarSteer.

**A**: Dynamic logs now extend past the last survey point

**B**: New segments can be added beyond the last survey point

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2312699992/Endless_Interp_Version_2022_3.png?version=1&modificationDate=1672777245037&cacheVersion=1&api=v2&width=760&height=399)

---

# **Creating multiple interpretations**

Each well can have multiple geosteering interpretations based on different correlations, users, typelogs, etc. There are two main methods to create new interpretations:

**Method 1:** New interpretations can be created through the context menu: *Right click Well > New > Interpretation*  
The interpretation then needs to be populated with horizons. (see [Horizons](/2.7+Horizons))

![Interpretation Overview_New Interp.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2312699992/Interpretation%20Overview_New%20Interp.png?version=1&modificationDate=1758144402171&cacheVersion=1&api=v2&width=435&height=306)

**Method 2:**Interpretations can be copy/pasted from the context menu. *Right click Interpretation > Copy/Paste.*  
                  Hotkeys Ctrl + C and Ctrl + V also function the same.

![Interpretation Overview_Interp Copy.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2312699992/Interpretation%20Overview_Interp%20Copy.png?version=1&modificationDate=1758144429645&cacheVersion=1&api=v2&width=318&height=340)

**Active/Non-active:**  When multiple interpretations exist for a single well the active interpretation, displayed in bold, can be manipulated in the geosteering window. Inactive interpretations can be displayed in the geosteering window (grayed out) but cannot be edited. To activate an interpretation either double click it in the object tree or *Right Click Interpretation > Set Active.*

---

# **Interpretation Format Tab**

The **Interpretation Format** tab becomes active when the interpretation is selected in the Object Tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2312699992/Interpretation%20Format%20Tab.png?version=1&modificationDate=1659460226367&cacheVersion=1&api=v2&width=776&height=151)

---

**Format**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2312699992/image2020-9-7_16-24-49.png?version=1&modificationDate=1600743730207&cacheVersion=1&api=v2&width=376&height=103)

**Fault display cutoff:** Set the fault throw minimum value for the fault to be displayed in the cross-section, map view and 3D view.  
**Display hidden segments:** When checked on, hidden segments will appear as grey geosteering horizons in the geosteering window. When checked off, no geosteering horizons are drawn for hidden segments. ([see Hiding Segments](/2.9+Segments#Hide/unhideasegment))

**Boundary Points:** (Geosteering mode only) Display/hide geosteering segment boundary points on wellbore in the geosteering window. Also use to change boundary colors.  
**Fault labels:** Display/hide fault throw value labels in the geosteering window.  
**Colored logs:**(Geosteering mode only) When checked on, geosteered segments in the vertical track are displayed with the color of the segment itself. When checked off, geosteered segments in the vertical track all have the same color.

Segment Color: You can adjust the segment color manually by going into the [interpretation spreadsheet](/2.3+Interpretation) or individually by using the [segment format tab](/2.9+Segments#TheSegmentFormatTab).

---

**Extend**

**Extend interpretation by:** Extends the geosteering horizons past the last survey point to a set distance. Horizon dip can be defined by the interpreted dip of the last segment or the average dip of the last grouped segments if using the [**Dip Averaging**](/5.2+Geosteering) tool.  If a grid is selected, the extended horizons will follow the selected grid to the distance of the extension.

**Reverse Extension:** Allows users to reverse the extension of Horizons based off of the last survey point to a set distance. Especially useful in situations where the well contains a large back build.

---

**Operations**

**Create tops from intersected horizons:**Creates a new topset under the active well in the object tree that includes a top at every location where the wellbore crosses a geosteering horizon based on the active interpretation.

Tops are not automatically updated when the geosteering interpretation is changed.

**Reset 0 TVT :** (Typewell Referencing/Geosteering mode only) Resets the TVT scale in the vertical track to TVT=0 at the surface. ([See Setting Horizon as TVT=0](/2.7+Horizons#TheHorizonFormatTab))

---

# **Interpretation Spreadsheet**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2312699992/Spreadsheet.png?version=1&modificationDate=1600743733277&cacheVersion=1&api=v2&width=554&height=456)

When in Geosteering mode, the Interpretation Spreadsheet can be accessed by right clicking on any interpretation and selecting Interpretation Spreadsheet. It contains all the data pertaining to the Geosteering sections. The MD and Dip values can be manually entered, the remaining fields are automatically calculated. The color of the sections can also be manually altered from the spreadsheet.

Bulk select can be used to select more than one horizon, and turn on or off the selected horizons.

The interpretation spreadsheet can only be accessed when in Geosteering mode.

# **Locked Interpretation**

Locking functionality for Solo Interpretations is made to prevent accidental changes and preserve historical data.

1. **Lock interpretation** simply by right clicking on the interpretation → Lock.

   Locked interpretation is marked by**a padlock**, and all options that may modify the interpretation are greyed out (Inactive).
2. **Unlock interpretation**  simply by right clicking on the interpretation → Unlock.

|  |
| --- |

Only users with "Role" set as "Manager" can Lock and Unlock interpretation!