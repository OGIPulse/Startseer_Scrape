# ROGII | Help Resources

Source: https://kb.solo.cloud/5.2+Geosteering

# **Getting Started**

Prior to geosteering, make sure that the [Typewell Referencing](/5.1+Typewell+Referencing) process has been completed!

Geosteering requires several mandatory datasets:

1. [Lateral well trajectory](/2.1+Wells)
2. [Lateral log(s)](/2.5+Logs) for correlation
3. [Typelog](/2.4+Typewell)
4. [Geosteering Horizons](/2.7+Horizons)

  

---

# **Geosteering Toolbar**

The **Geosteering Toolbar** becomes active upon entering Geosteering mode.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/image2025-5-2_14-8-48.png?version=1&modificationDate=1746216529345&cacheVersion=1&api=v2&width=1745&height=150)

---

**Thickness**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/image2020-9-9_15-30-33.png?version=1&modificationDate=1599687035104&cacheVersion=1&api=v2)

The **thickness change tool** allows users to alter the thickness of horizons while keeping the dip unaffected. For detailed instructions on using this tool, refer to [Section 5.2.3 Thickness Change](/5.2.3+Thickness+Change).

---

**Segments**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/image2025-5-2_14-9-16.png?version=1&modificationDate=1746216558007&cacheVersion=1&api=v2&width=382&height=150)

**New segment:** Start a new segment by clicking this button and then moving your mouse to the horizontal, vertical, or geosteering cross section to select the location of the new segment. **Interpretation spreadsheet:** Opens the spread sheet associated with the interpretation. For more information, refer to [Section 2.3 Interpretation](/2.3+Interpretation). **Hide before:** Hides the preceding log data in the vertical correlation track to make the track less cluttered and interpreting easier.  There is an option in the drop down to still show the most recent 2 or 4 segments **Keep landing:** When "Hide segments before active one" is selected, this option will not hide the segments above the landing  
**Hide after:** Hides the proceeding log data in the vertical correlation track to make the track less cluttered and interpreting easier.

---

**Operations**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/image2020-9-9_15-31-23.png?version=1&modificationDate=1599687084532&cacheVersion=1&api=v2)

**Move:** Switch between segments. This can also be achieved by using the left and right arrow keys of your keyboard.  
**Merge:** Merge active segment with the segment beside it. This will extend the active segments dip to the further boundary of the adjacent segment, eliminating the adjacent segment.  
**Adopt**: Have the active segment take on the interpreted dip of the adjacent segment while retaining the individual segment's boundaries.

  

---

**Actions**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/image2020-9-9_15-31-43.png?version=1&modificationDate=1599687104961&cacheVersion=1&api=v2)

The **Undo** and **Redo** buttons work in relation to geosteering interpretations only. Use to undo/redo a change made to a segment.

---

**Miscellaneous and Report**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Report%20Template_Zone%20Stats_Hint.png?version=1&modificationDate=1659389193832&cacheVersion=1&api=v2&width=396&height=96)

**Zone Statistics:** Calculates various statistics regarding each zone between horizons.

**Typelog thickness:** Reset any thickness changes back to the original typewell thickness.

**Report Template:**StarSteer features custom reporting templates, which can include unlimited pages, user-defined parameters, default fields, and custom layouts. Your install comes with the ROGII Standard Report template, but it is possible to customize your own. For more information on creating templates, send us a request at **[support@rogii.com](mailto:support@rogii.com).**

**Make report:** create a PDF report based on the current screen configuration. Some users may prefer to create a Strip Log in 1:1 scale with the [screenshot tool](/1.3.7+Tools+Ribbon). For more information, see [Section 6.2 Reporting](/6.2+Reporting+and+print+to+PDF).

**Hint:** Hover over the "i" to see a list of functions that can be performed while in Geosteering Mode and for a list of useful keyboard Hot Keys.

---

# **Geosteering Process**

To start geosteering, click on the Geosteering mode button on the top toolbar. Once clicked, a new interpretation will appear under the active lateral well.

.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Screenshot%202025-05-02%20141527.png?version=2&modificationDate=1746217491771&cacheVersion=1&api=v2)

## **Getting Started**

*For further information on any of these steps, click the link or scroll down.*

******Step 1******: [Geosteering Horizons](/2.7+Horizons).  
Create the horizons by right clicking the [Topset](/2.10+Tops) → Create Horizons. Once created, the geosteering horizons will be located beneath the Interpretation.

******Step 2******: Activate the [segment](/2.9+Segments) to begin geosteering.  
To begin geosteering a segment, it must first be activated which is done by clicking above or below the colored segment bar.

******Step 3******: Segment Boundaries- Geosteering Cross Section.  
Blue segment boundary- Segment start   Green segment boundary- Segment end. Moving these boundaries hides or shows data.

******Step 4******: Create New Segments.  
Split the one larger segment into multiple, smaller segments for ease of steering.

******Step 5******: Hide Segments After Active One.  
Hides preceding segments. It is recommended to always click this button before beginning to geosteer.

******Step 6******: Correlating Logs.  
Click and drag the green segment boundary to move the curve into a position where it best matches the typelog. [5.2 Correlating Logs](/5.2+Geosteering).

******Step 7******: Creating a Fault.  
Place the cursor at a point between the blue and green segment boundary, click and drag to detach the segment. [5.2 Faults](/5.2+Geosteering).

---

### **Geosteering Horizons**

Geosteering Horizons define a specific depth of a certain formation or marker of interest along the extent of the lateral. The depth and dip of these horizons are defined by the geosteering interpretation and log correlation performed throughout the geosteering process. **Horizons** are generally created from the **topset** loaded into the linked **typewell** used in [Typewell Referencing](/5.1+Typewell+Referencing) and can be created directly from this typewell. They can also be created for a specific interpretation by [manually selecting their depth](/2.7+Horizons) or by batch creating horizons from a topset in the lateral..

Typewells are automatically Starred when interpretations are created from its Topset.

**Creating Geosteering Horizons from Typewell Tops.**Right click on Topset of linked typewell → Create horizons.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/image2020-9-9_16-2-38.png?version=1&modificationDate=1599688959671&cacheVersion=1&api=v2&width=365&height=504)

**Creating Geosteering Horizons from Lateral Well Tops.**Right click on Topset of lateral well → Create horizons.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/image2020-9-9_16-1-50.png?version=1&modificationDate=1599688911889&cacheVersion=1&api=v2&width=374&height=429)

---

### **Segments**.

When a user first enters Geosteering mode, there will be one colored segment bar which spans the entire length of the lateral. By default, the entire lateral is described with one segment with a 90 dip.

**Activating Segments.**

To begin geosteering, there must be an active segment. To activate a segment, click above or below the colored segment bar in the geosteering cross section window or the horizontal track. This will turn the segment bar and the corresponding gamma red.

Do not click on the colored segment bar itself. This will "hide" the corresponding log.

---

**Adding a new segment.**

There are three different ways to add a new segment:  
   1. Select "New Segment" in the Geosteering mode tab *or,*

   2. Right click in the geosteering cross section, vertical track or horizontal track and select "New segment" *or,*

   3. Click the "N" key on the keyboard.

Once the user has done one of these three steps, the mouse can be placed and clicked where the new segment is desired on either the vertical, horizontal, or cross section windows.

**Hiding Segments.**

To hide a segment, click on the colored segment bar above the cross section window.

**Deleting Segments.**

To delete a segment, simply right click anywhere within the segment and select "Delete segment".

### **Endless Interpretation**

* Interpretations now go beyond the last survey point giving you the flexibility to plan and change structure for the future.
* Interpretation segments are always tied to MD values. If you have a bit projection, or an extension to a target line or a well plan, it will be tied to that extension. Otherwise, it will be extended in the vector of the last survey point.
* Dynamic logs can be used for pre-job modeling and while drilling estimations ahead of the bit. Dynamic logs, dynamic image logs, and forward model resistivity logs are now displayed for any extension (to a target line or a well plan).
* Tops and image log dips can be displayed and picked in well extensions or bit projection and can be used to track MD.
* Zone statistics calculated based on well plan or target line in Endless Interpretation and in-zone statistics now include bit projection.

Warning:

 

* Be aware, once edited in StarSteer 2022.3 and later, the interpretation will be updated to a new format and will not be visible in earlier versions of StarSteer.

**Feature A**: Dynamic logs now extend past the last survey point

**Feature B**: New segments can be added beyond the last survey point

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Endless_Interp_Version_2022_3.png?version=2&modificationDate=1672952561338&cacheVersion=1&api=v2&width=760&height=400)

**Feature C**: Tops and image log dips can be picked and displayed on the bit projection or well extension

**Feature D**: MD scale extends in cross-section beyond last survey point.

**Feature E**: Track MD and other parameters in the log track track along actual trajectory.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/image2023-9-28_14-48-1.png?version=1&modificationDate=1695934082560&cacheVersion=1&api=v2&width=691&height=400)

**Additional Features**

**Segment boundary snapping:** Easily snap your segment back to last survey point after extending interpretation.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Snap2.0.gif?version=1&modificationDate=1696282653167&cacheVersion=1&api=v2)

**Zone statistics**: Exit/Enter calculated based on extension path (well plan or target line extension).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Zone%20Stats.gif?version=1&modificationDate=1696282626791&cacheVersion=1&api=v2)

**Target Line Projection**

The location of the target line is now projected onto the vertical track and denoted by an open red arrow seen below.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Target_Line_Projection_2022_3.png?version=1&modificationDate=1672954443912&cacheVersion=1&api=v2&width=696&height=400)

**Trajectory Table**

Table is displayed directly on the geosteering cross-section.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/table.png?version=1&modificationDate=1734554020507&cacheVersion=1&api=v2&width=511&height=400)

---

# **Correlating Logs** .

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Geosteering.mp4)

Once a segment has been created, it can be correlated with the typewell log in the vertical track. This is done using the green, horizontal segment boundary to "stretch and squeeze" the segment into position. When making the correlation between a segment and the typelog, the apparent dip of the horizon is being calculated; this dip is displayed at the end of the green and blue lines in the vertical track, as well as in the colored segment bar on the horizontal track.

When correlating in the vertical track, use the green line. The blue line can be used, however it will affect correlations made previously.

---

# **Faults** .

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/creating a fault.mp4)

Faults can be created in the vertical track by placing the mouse at any point between the green and blue line of the segment and dragging the segment up or down, as shown in the video. They can also be created by grabbing the horizon between the segment boundaries in the Geosteering cross section and dragging it up or down. Additionally, double clicking the the segments green or blue lines in either the cross section or the vertical track will create a single fault. Double clicking this line again will connect the two segments back together.

.  
.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/fault.png?version=1&modificationDate=1544420120096&cacheVersion=1&api=v2&width=285&height=335)

A fault can be identified by:  
**1:** An open circle along the segment boundary.  
**2:** The throw value displayed at the top horizon.

To remove a fault, use one of the three methods:  
**1**) Click "Undo" on the geosteering tab ribbon or "ctrl + z".  
**2**) Double click with the left mouse button on the segment boundary. The open circle will become closed, denoting it has become a dip change instead of a fault.   
**3**) Right click on the segment boundary and select "dip change".

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Removing a fault.mp4)

---

# **Zone Statistics**

****![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/image2020-12-7_14-58-2.png?version=1&modificationDate=1607378284688&cacheVersion=1&api=v2&width=952&height=440)****

******Note 1******: Right-click → add all zones to auto-populate all the zones possible between the horizons.  
******Note 2******: Set MD constraints for the zone calculations.  
******Note 3******: Set the From and To horizons by double-clicking on the horizon name and choosing from the drop-down.

A detailed report of this data can be exported in Excel format. See [Section 4.3](/4.3+Interpretations) for more details

**Dip @ last survey point**- Horizon dip at last survey point.  
**Average dip in zone**- Average horizon dip for the lateral in that zone.  
**In zone tally**- (A+C in zone 1) Total distance drilled from MD range start to BHL.  
**Out of zone tally**- (B in zone 1) Total distance drilled from MD range start to BHL.  
**% in zone**- (A+C)/(A+B+C) for zone 1.  
**In zone VS**- Delta VS A + Delta VS C for zone 1.  
**Vertical distance to top horizon at last survey point** (Ht for zone 1) - TVD distance from BHL to top horizon.  
**Vertical distance to bottom horizon at last survey point** (Hb for Zone 1) - TVD distance from BHL to base horizon.  
**Exit/Enter the zone in** (EEZ for zone 1) - distance to drill before the well exits the zone, assuming constant well inclination and horizon dip.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/zone%20stats%20diagram.png?version=1&modificationDate=1544138697625&cacheVersion=1&api=v2&width=683&height=250)

---

# **Thickness Change**

******![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Screenshot%202025-05-02%20142932.png?version=1&modificationDate=1746218046539&cacheVersion=1&api=v2)******

******Step 1******: Activate thickness change mode.   
Activate the thickness change mode by clicking "Thickness Change".  
  
******Step 2******: Select thickness change type.   
Right click on the segment horizon to choose between "Proportional", "Parallel top" or "Parallel bottom" *see below for descriptions.*

******Step 3******: Use nodes to change horizon dip.  
Click and drag the node to change formation dip if necessary.  
  
******Step 4******: Use horizons to change thickness.   
Click and drag the horizon to change the horizon thickness.  
  
******Step 5******: Revert back to typelog thickness if necessary.   
Click "Typelog thickness" to restore the segment to original thickness.  
  
******Note 6******: Denoting edited segments.   
The formation dip is indicated by stars when horizons are not parallel in the segment.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Types%20of%20bedding.png?version=1&modificationDate=1544161792543&cacheVersion=1&api=v2)

Fill the horizons with [typelog gamma fill](/2.7+Horizons) before beginning to make thickness changes- it will make it easier to visualize.

---

**Calculating dips of segments.**

When a section has horizons with more than one dip, the interpretation spreadsheet will show the most likely dip. (ie if two horizons have a dip of 92.2° and one horizon has a dip of 91.5°, the dip shown will be 92.2°)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Interp%20spreadsheet.png?version=1&modificationDate=1544417706129&cacheVersion=1&api=v2)

**Dip Averaging**

For calculating the dip over broader areas, use the **Dip Averaging** slide bar to combine smaller segments with similar dips without affecting the dips of the individual segments.     
  
![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Dip%20Averaging.png?version=1&modificationDate=1659372865237&cacheVersion=1&api=v2&width=436&height=130)

The average dip value will display over the combined segments.  The [Extend Horizons](/2.3+Interpretation) options will be based on the last group of segments set by the **Dip Averaging** tool.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Dip%20Averaging%20-%20Aug%204,%202022.gif?version=1&modificationDate=1659631910705&cacheVersion=1&api=v2&width=750&height=539)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997720121/Dip%20Averaging%20Cross%20Section%20Zoom.png?version=1&modificationDate=1659374047142&cacheVersion=1&api=v2&width=798&height=250)