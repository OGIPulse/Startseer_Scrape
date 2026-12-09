# ROGII | Help Resources

Source: https://kb.solo.cloud/6.4+Well+Planning

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [6. Additional Features](/6.+Additional+Features)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

6.4 Well Planning

The interactive landing and well planning tool allows users to design and visualize the projected well plan, calculate or constrain DLS and add planned survey points to well trajectory. Target Lines can be edited in Map View or Cross-Section View.

---

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/735182905/Target%20line.png?version=1&modificationDate=1599764635266&cacheVersion=1&api=v2&width=900&height=488)

To create and edit the Target Line refer to section [2.13 Target line](/2.13+Target+Line).

After creating a target line:

**Step 1**: Select the Target Line in the object tree by left-clicking once, then go to the Format tab > Edit Target Line.

**Step 2**: Enable "Extend trajectory" checkbox. If necessary, add an achievable dog-leg constraint (DLS) in the box directly below.

**Step 3**: On the geosteering cross-section or map view windows, adjust the target line by dragging its endpoints and midsection. As long as the path is achievable with the DLS constraints given, a dashed line will appear, connecting the last survey point to the target line. Adjust the target line to move the trajectory into place.

**Step 4**: Click the Append button to convert the dashed line to three new survey points. Access the Well Trajectory spreadsheet to view details.

As a best practice, set your target line inclination in Cross-Section View, then switch to Map View to adjust azimuth.

---

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/735182905/spreadsheet.png?version=2&modificationDate=1545083349827&cacheVersion=1&api=v2&width=459&height=249)

Additionally, the target line parameters can be manually input or edited in the Target Line spreadsheet.

The blue column is associated with the blue node of the target line, and the green column is associated with the green node.

For more information on the Target line Spreadsheet, please refer to [Section 2.13](/2.13+Target+Line#Target Line Spreadsheet)

---

## **Extension of Trajectory to a Well Plan (**[**See Section 2.2 Well Plan**](/2.2+Well+plan)**)**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/735182905/Section2_2_Well%20Plan_Tab_2022_3.png?version=1&modificationDate=1672955740819&cacheVersion=1&api=v2&width=654&height=149)

**Extend trajectory:** Extends the trajectory to the well plan based on a defined DLS.  
**DLS:**Set the maximum allowed dog-leg severity. Click on the checkbox and define the achievable DLS. The dashed projected trajectory will only be drawn if the DLS can be honored at the given position.

# **Endless Interpretation (**[**See Section 2.3 Interpretation**](/2.3+Interpretation)**)**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/735182905/Endless_Interp_Version_2022_3.png?version=1&modificationDate=1672955899001&cacheVersion=1&api=v2&width=760&height=399)

Interpretations now go beyond the last survey point giving you the flexibility to plan and change structure for the future.

* Interpretation segments are always tied to MD values. If you have a bit projection, or an extension to a target line or a well plan, it will be tied to that extension. Otherwise, it will be extended in the vector of the last survey point.
* Dynamic logs for can be used for pre-job modeling and while drilling estimations ahead of the bit. Dynamic logs are now displayed for any extension (to a target line or a well plan).
* Be aware, once edited in StarSteer 2022.3 and later, the interpretation will be updated to a new format and will not be visible in earlier versions of StarSteer.

**A**: Dynamic logs now extend past the last survey point

**B**: New segments can be added beyond the last survey point

# **Target Line Projection (**[**See Section 5.2 Geosteering**](/5.2+Geosteering)**)**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/735182905/Target_Line_Projection_2022_3.png?version=1&modificationDate=1672956088923&cacheVersion=1&api=v2&width=696&height=399)

The location of the target line is now projected onto the vertical track and denoted by an open red arrow seen below.

**Tip:**

Trajectories can be extended toward the Well Plan, and the Well Plan can then be extended toward the Target Line.