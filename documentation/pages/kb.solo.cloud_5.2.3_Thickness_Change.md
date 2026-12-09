# ROGII | Help Resources

Source: https://kb.solo.cloud/5.2.3+Thickness+Change

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [5. Modes & Modules /](/5.+Modes+Modules) [5.2 Geosteering](/5.2+Geosteering)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

5.2.3 Thickness Change

**Thickness Change**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3705896961/image2020-9-9_15-30-33.png?version=1&modificationDate=1651762688912&cacheVersion=1&api=v2&width=68&height=101)

The **thickness change tool** allows users to alter the thickness of horizons while keeping the dip unaffected.

---

# **Thickness Change**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3705896961/ThicknessChange%20diagram_2020.3.png?version=1&modificationDate=1651762687317&cacheVersion=1&api=v2&width=1604&height=864)

**Step 1**: Activate thickness change mode.   
Activate the thickness change mode by clicking "Thickness Change" (Must be in Geosteering Mode).  
  
**Step 2**: Select thickness change type.   
Right click on the segment horizon to choose between "Proportional", "Parallel top" or "Parallel bottom" *see below for descriptions.*

**Step 3**: Use nodes to change horizon dip.  
Click and drag the node to change formation dip if necessary.  
  
**Step 4**: Use horizons to change thickness.   
Click and drag the horizon to change the horizon thickness.  
  
**Step 5**: Revert back to typelog thickness if necessary.   
Click "Typelog thickness" to restore the segment to original thickness.  
  
**Note 6**: Denoting edited segments.   
The formation dip is indicated by stars when horizons are not parallel in the segment.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3705896961/Types%20of%20bedding.png?version=1&modificationDate=1651762691582&cacheVersion=1&api=v2&width=818&height=170)

Fill the horizons with [typelog gamma fill](/2.7+Horizons) before beginning to make thickness changes- it will make it easier to visualize.

2027.0.38 onwards. The formation dip logic has changed. When horizons in a segment are not parallel, the dip is shown between asterisks (e.g. \*90.3\*). This value is the dip of the upper horizon closest to the wellbore. Hover over the segment bar to see a tooltip with the dip of each horizon

---

**Calculating dips of segments.**

When a section has horizons with more than one dip, the interpretation spreadsheet will show the most likely dip. (ie if two horizons have a dip of 92.2° and one horizon has a dip of 91.5°, the dip shown will be 92.2°)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3705896961/Interp%20spreadsheet.png?version=1&modificationDate=1651762690951&cacheVersion=1&api=v2&width=550&height=261)

**For the new version of StarsSteer (2027.0.38) onwards: When a segment has horizons with more than one dip, the value shown is the dip of the upper horizon closest to the wellbore (not the most common dip). For example, if the wellbore is in DUVERNAY\_4 (90.28°) and the other horizons are at 91.64°, 88.52° and 88.19°, the segment shows \*90.3\* (image below)**

![image (11)-20261114-041414.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3705896961/image%20(11)-20261114-041414.png?version=1&modificationDate=1794629720063&cacheVersion=1&api=v2&width=483&height=380)