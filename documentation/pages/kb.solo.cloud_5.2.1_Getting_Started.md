# ROGII | Help Resources

Source: https://kb.solo.cloud/5.2.1+Getting+Started

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [5. Modes & Modules /](/5.+Modes+Modules) [5.2 Geosteering](/5.2+Geosteering)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

5.2.1 Getting Started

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

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/image2020-9-9_15-30-2.png?version=1&modificationDate=1647284203981&cacheVersion=1&api=v2)

---

**Thickness**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/image2020-9-9_15-30-33.png?version=1&modificationDate=1647284203786&cacheVersion=1&api=v2)

The **thickness change tool** allows users to alter the thickness of horizons while keeping the dip unaffected. For detailed instructions on using this tool, refer to [5.2.3 Thickness Change](/5.2.3+Thickness+Change).

---

**Segments**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/image2020-9-9_15-30-55.png?version=1&modificationDate=1647284203582&cacheVersion=1&api=v2)

**New segment:** Start a new segment by clicking this button and then moving your mouse to the horizontal, vertical, or geosteering cross section to select the location of the new segment. **New segment type:** Select whether new segments are separated by dip changes (default) or faults. **Interpretation spreadsheet:** Opens the spread sheet associated with the interpretation. For more information, refer to [Section 2.3 Interpretation](/2.3+Interpretation). **Hide segments before active one:** Hides the preceding log data in the vertical correlation track to make the track less cluttered and interpreting easier.Option in the drop down to still show the most recent 2 or 4 segments **Keep landing:** When "Hide segments before active one" is selected, this option will not hide the segments above the landing  
**Hide segments after active one:** Hides the proceeding log data in the vertical correlation track to make the track less cluttered and interpreting easier.

---

**Operations**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/image2020-9-9_15-31-23.png?version=1&modificationDate=1647284203382&cacheVersion=1&api=v2)

**Move:** Switch between segments. This can also be achieved by using the left and right arrow keys of your keyboard.  
**Merge:** Merge active segment with the segment beside it. This will extend the active segments dip to the further boundary of the adjacent segment, eliminating the adjacent segment.  
**Adopt**: Have the active segment take on the interpreted dip of the adjacent segment while retaining the individual segment's boundaries.

  

---

**Actions**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/image2020-9-9_15-31-43.png?version=1&modificationDate=1647284203188&cacheVersion=1&api=v2)

The **Undo** and **Redo** buttons work in relation to geosteering interpretations only. Use to undo/redo a change made to a segment.

---

**Miscellaneous and Report**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/image2020-9-9_15-32-23.png?version=1&modificationDate=1647284202986&cacheVersion=1&api=v2)

**Zone Statistics:** Calculates various statistics regarding each zone between horizons. For more information, see [5.2.2 Zone Statistics](/5.2.2+Zone+Statistics).

**Typelog thickness:** Reset any thickness changes back to the original typewell thickness.

**Make report:** create a PDF report based on the current screen configuration. For more information, see [Section 6.2 Reporting](/6.2+Reporting+and+print+to+PDF).

---

# **Geosteering Process**

To start geosteering, click on the Geosteering mode button on the top toolbar. Once clicked, a new interpretation will appear under the active lateral well.

.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/Overview_2020.2.png?version=1&modificationDate=1647284202795&cacheVersion=1&api=v2)

## **Getting Started**

*For further information on any of these steps, click the link or scroll down.*

**************Step 1**************: [Geosteering Horizons](/2.7+Horizons).  
Create the horizons by right clicking the [Topset](/2.10+Tops) → Create Horizons. Once created, the geosteering horizons will be located beneath the Interpretation.

**************Step 2**************: Activate the [segment](/2.9+Segments) to begin geosteering.  
To begin geosteering a segment, it must first be activated which is done by clicking above or below the colored segment bar.

**************Step 3**************: Segment Boundaries- Geosteering Cross Section.  
Blue segment boundary- Segment start   Green segment boundary- Segment end. Moving these boundaries hides or shows data.

**************Step 4**************: Create New Segments.  
Split the one larger segment into multiple, smaller segments for ease of steering.

**************Step 5**************: Hide Segments After Active One.  
Hides preceding segments. It is recommended to always click this button before beginning to geosteer.

**************Step 6**************: Correlating Logs.  
Click and drag the green segment boundary to move the curve into a position where it best matches the typelog. [5.2 Correlating Logs](#id-5.2.1GettingStarted-CorrelatingLogs)

**************Step 7**************: Creating a Fault.  
Place the cursor at a point between the blue and green segment boundary, click and drag to detach the segment. [5.2 Faults](#id-5.2.1GettingStarted-Faults)

Geosteering mode is now accessible for an empty trajectory. Utilized the "extension to a well plan" to prepare a pre-job interpretation.

---

### **Geosteering Horizons**

Geosteering Horizons define a specific depth of a certain formation or marker of interest along the extent of the lateral. The depth and dip of these horizons are defined by the geosteering interpretation and log correlation performed throughout the geosteering process. **Horizons** are generally created from the **topset** loaded into the linked **typewell** used in [Typewell Referencing](/5.1+Typewell+Referencing) and can be created directly from this typewell. They can also be created for a specific interpretation by [manually selecting their depth](/2.7+Horizons) or by batch creating horizons from a topset in the lateral..

Typewells will automatically be Starred when interpretations are created from its Topset.

**Creating Geosteering Horizons from Typewell Tops.**Right click on Topset of linked typewell → Create horizons.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/image2020-9-9_16-2-38.png?version=1&modificationDate=1647284201984&cacheVersion=1&api=v2&width=365&height=504)

**Creating Geosteering Horizons from Lateral Well Tops.**Right click on Topset of lateral well → Create horizons.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/image2020-9-9_16-1-50.png?version=1&modificationDate=1647284202602&cacheVersion=1&api=v2&width=374&height=429)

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

---

# **Correlating Logs** .

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/Geosteering.mp4)

Once a segment has been created, it can be correlated with the typewell log in the vertical track. This is done using the green, horizontal segment boundary to "stretch and squeeze" the segment into position. When making the correlation between a segment and the typelog, the apparent dip of the horizon is being calculated; this dip is displayed at the end of the green and blue lines in the vertical track, as well as in the colored segment bar on the horizontal track.

When correlating in the vertical track, use the green line. The blue line can be used, however it will affect correlations made previously.

---

# **Faults** .

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/creating a fault.mp4)

Faults can be created in the vertical track by placing the mouse at any point between the green and blue line of the segment and dragging the segment up or down, as shown in the video. They can also be created by grabbing the horizon between the segment boundaries in the Geosteering cross section and dragging it up or down. Additionally, double clicking the the segments green or blue lines in either the cross section or the vertical track will create a single fault. Double clicking this line again will connect the two segments back together.

.  
.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/fault.png?version=1&modificationDate=1647284205977&cacheVersion=1&api=v2&width=285&height=335)

A fault can be identified by:  
**1:** An open circle along the segment boundary.  
**2:** The throw value displayed at the top horizon.

To remove a fault, use one of the three methods:  
**1**) Click "Undo" on the geosteering tab ribbon or "ctrl + z".  
**2**) Double click with the left mouse button on the segment boundary. The open circle will become closed, denoting it has become a dip change instead of a fault.   
**3**) Right click on the segment boundary and select "dip change".

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3643604993/Removing a fault.mp4)