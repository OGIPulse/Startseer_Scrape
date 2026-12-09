# ROGII | Help Resources

Source: https://kb.solo.cloud/5.1+Typewell+Referencing

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [5. Modes & Modules](/5.+Modes+Modules)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

5.1 Typewell Referencing

# **As of StarSteer version 2025.2, this mode is no longer available.**

Typewell Referencing is the first step towards setting up a geosteering project after the appropriate well and typewell data is loaded. The minimum data to begin geosteering includes the lateral well survey, the lateral well logs to be used for geosteering, and the associated typelogs. This process is done for two main reasons:

1. **Association of lateral wells to typewells:** As StarSteer is a multiwell environment, typewell referencing associates a specific lateral with one/mulitple typewells that are to be used for geosteering log correlation. When multiple typewells are used, each typewell needs to undergo it's own typewell referencing process.
2. **Vertical shift of typelog:** The second reason for typewell referencing is to shift the typelog vertically (in TVT scale) to find a common marker between it and the associated log from the lateral well. This shift accounts for any structure that may be present between the typewell and the lateral to make sure the typelog ties in with the lateral well at a specific marker for correlation. For more information on type wells see [Section 2.4](/2.4+Typewell).

# **Typewell Referencing Overview (StarSteer 2025.2)**

Starting from **StarSteer 2025.2**, the *Typewell Referencing* mode has been deprecated and is no longer part of the standard geosteering workflow. However, you can still follow the same steps previously used for typewell referencing:

****Step 1:**  Link typewell(s) to the active well**  
A. To link typewell(s), right-click on the desired typewell(s) in the **Object Tree** and select **"Link"** from the context menu. This can be done for one or multiple typewells intended for geosteering log correlation, especially when using multiwell geosteering.  
B. To unlink typewell(s), right-click on the typewell(s) in the **Object Tree** and choose **"Unlink"** from the context menu.

                                                                             ![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997490689/image2025-8-27_11-6-19.png?version=1&modificationDate=1756281980683&cacheVersion=1&api=v2&width=256&height=400)            ![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997490689/image2025-8-27_11-7-8.png?version=1&modificationDate=1756282029432&cacheVersion=1&api=v2&width=255&height=400)  
      
**Step 2: Shifting the typelog.**  
  
A. Once the two wells are linked, it is possible to shift the typelog in the vertical track on the right. Make sure both the typelog and the relevant log from the lateral are checked on so that they appear in the vertical track.   
B. To shift the typelog, right-click in the **Vertical Track** and enable **"Typewell Shift"** from the context menu. Then, left-click on the log in the vertical track and drag it up or down to align a common marker with the lateral. Ideally the marker will be close to the landing of the well. Once the logs have been aligned on the marker, simply release the mouse button. The top toolbar will indicate how much depth shift was performed.  
C. The shift can be performed only in TVT scale.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997490689/image2025-8-27_11-50-53.png?version=1&modificationDate=1756284654924&cacheVersion=1&api=v2&width=208&height=400)             ![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997490689/image2025-8-27_11-51-37.png?version=1&modificationDate=1756284698435&cacheVersion=1&api=v2&width=209&height=399)

**Step 3: Set Interpretation Start.**

The **Interpretation Start** defines the depth (MD) at which geosteering begins, typically set near the well’s landing point.

To set it:

1. Ensure you are in **Geosteering Mode**.
2. Right-click on either the **Vertical Track**, **Horizontal Track**, or the **Geosteering Cross-Section**, and select **"Set Interpretation Start"** from the context menu.
3. Then, click either along the wellbore in the cross-section or on the log in the vertical track to place the start point.

A cross-pointer will appear between the cross-section and vertical track to help guide accurate placement.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997490689/image2025-8-27_12-15-5.png?version=1&modificationDate=1756286107108&cacheVersion=1&api=v2&width=585&height=250)

The vertical track always stays in TVT scale, regardless of mode.

# Typewell Referencing Tutorial Video:

---

# **Typewell Referencing Overview (StarSteer 2025.1 and earlier)**

******Step 1******: Select lateral well and typewell to be linked.  
First, the user needs to decide which lateral well and typewell are to be references to each other. These two wells need to be set to "**active**" by either double clicking the well in the object tree or right-click on the well > "**Set active**". The two wells will appear in bold in the object tree. Once selected the Typewell and the Lateral well will appear under the "Active Object" section in the tool bar and will have an initial status of "Unlinked".

******Step 2******: Link the two wells.  
Next, click the "**Link**" button on the top ribbon to associate the two wells. A linked typewell appears in red in the object tree. The active linked typewell (well of which the typelog will be shifted) appears in bold and red. To unlink a typewell, if it won't be used for geosteering purposes, simply click the "**Unlink**" button in the toolbar.

******Step 3******: Shifting the typelog.  
**A.** Once the two wells are linked, it is possible to shift the typelog in the vertical track on the right. Make sure both the typelog and the relevant log from the lateral are checked on so that they appear in the vertical track.   
**B.**To shift the typelog, simply left click on the log in the vertical track and move it up and down to find a common marker with the lateral. Ideally the marker will be close to the landing of the well. Once the logs have been aligned on the marker, simply release the mouse button. The top toolbar will indicate how much depth shift was performed.  
**C.**The shift can be performed in both TVD or TVT scale by toggling on the check box in the top toolbar. When in TVT scale, the projection of the lateral log data onto the vertical track is based on the geosteering interpretation that already exists.

******Step 4******: Set Interpretation Start.  
Lastly, the interpretation start has to be set at a specific MD. The interpretation start defines the point from which the well will be geosteered. This point is usually chosen close to landing. To set it, click the "**Set Interpretation Start**" button in the toolbar and click either along the wellbore in the cross-section, or on the log in the vertical track to set the start. A cross-pointer appears between the cross-section and vertical track to help guide the location.

1. To link a second typewell, simply set the second typewell as active in the object tree and then repeat steps 1-4 listed above.
2. The interpretation start can be set even when there is no linked typwell.
3. Set Interpretation start can be changed after geosteering has started in the Typewell Referencing mode. It can also be changed in the Geosteering mode by dragging the start segment boundary (blue) of the first segment in the interpretation. [See Geosteering for more information.](/5.2+Geosteering)
4. To compare thicknesses between 2 typewells while performing the Typewell Referencing Process, use the TVT scale projection checkbox!

When creating geosteering horizons from tops loaded in the typewell (see Geosteering Mode) there is no dynamic link between the thicknesses and depth of the horizons and the associated tops on the typewell. For example, once horizons are created, and the depths of the tops on the typewell are changed, the horizon depths are **NOT** automatically updated. If changes are made on the tops and are required for the geosteering interpretation, simply delete the horizons from the interpretations (not the interpretation itself) and then recreate the horizons from new tops in the typewell.

---

# Typewell Referencing Tutorial Video:

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/997490689/typewellreferencing.mp4)

After Typewell Referencing has been completed the process of geosteering can be started.