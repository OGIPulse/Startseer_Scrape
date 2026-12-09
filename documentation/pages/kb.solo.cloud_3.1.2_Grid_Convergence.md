# ROGII | Help Resources

Source: https://kb.solo.cloud/3.1.2+Grid+Convergence

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [3. Data Import /](/3.+Data+Import) [3.1 Lateral](/3.1+Lateral)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

3.1.2 Grid Convergence

# Overview

---

**Grid Convergence** is the angle between True North and Grid North.

**Tip**

*Did you know*... Directional companies typically operate in True North in **Canada, Alaska** and **North Dakota** (and a few other States) as well as outside of North America, while the rest of the **USA** typically operates in Grid North. Something to be mindful of when looking at your survey files!

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425033810/image2018-5-10_16-1-18.png?version=1&modificationDate=1525978882258&cacheVersion=1&api=v2&width=544&height=249)

* Depending on the survey company, a well’s azimuth is reported in either **True North** or **Grid North** on the well survey. The majority of survey reports indicate this in the header (you may have to contact your service provider if it is missing).
* **StarSteer** **requires** **Grid North** for well azimuths when importing trajectories. If the survey is in True North, a convergence angle will be indicated on the report.
* [![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425033810/Grid%20North%20vs%20True%20North%20ver%203%20ref%20as%20footer%20posted%20June%2021%202022.docx?version=1&modificationDate=1669650698845&cacheVersion=1&api=v2)

Your grid convergence angle will be either positive or negative. Enter into StarSteer as shown on the survey report.

A convergence angle is not necessary for geosteering. It is required when plotting the data in map view or 3D view. However, if not entered correctly, the azimuth and VS values of your survey report may not align properly with the ones listed in the [well spreadsheet](/2.1+Wells).

## **Setting a Convergence Angle in StarSteer**

---

In the **Trajectory Spreadsheet**, StarSteer allows the user to set a convergence angle. When a grid convergence is applied, StarSteer assumes your directional survey was originally in True North, and creates a new calculated column called "AZIM TN" (True North Azimuth). This allows the user to read azimuth columns in both True and Grid North.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425033810/spreadsheet.png?version=1&modificationDate=1639598032240&cacheVersion=1&api=v2&width=1599&height=365)

**Warning!**

Keep in mind that applying Grid Convergence will also have an effect on your N/S, E/W, and thus your X/Y UTM coordinates. This can create confusion when comparing bottom-line surveys between your StarSteer spreadsheet and your directional survey. Read below to learn about applying the correct **Azimuth VS Correction**.

## **Azimuth VS Correction**

---

When we read a survey file in True North, we must understand that we need to convert the survey values into Grid North for proper display in StarSteer. In the example above, you can see that the user has entered the Azimuth VS and Convergence Angle as per the directional survey file. If we're interested in displaying the well properly, we've only done half the work so far! Since the Azimuth VS is still stuck in True North, we must apply a **correction factor** in order to shift this azimuth into Grid North. For every amount of convergence factor applied, the opposite must be applied to the Azimuth VS direction in order to line up properly (ie. +1.5 grid convergence means we must -1.5 from the Azimuth VS). Once this Azimuth VS correction factor is applied, the VS column bottom line will match the directional surveys. **Note**: The N/S, E/W in StarSteer is still calculated in Grid North and **WILL NOT** match your directional surveys. Everything else, including the UTM X and Y coordinates will match between StarSteer and the directional surveys if the Grid Convergence and Azimuth VS Correction is applied for directional surveys in True North.

---

## **Example:**

This well is in True North, with an original Azimuth VS of 326°, and no grid convergence. The user is yet to shift the well survey into Grid North.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425033810/1.png?version=2&modificationDate=1639598914917&cacheVersion=1&api=v2&width=451&height=399)

This well has a +1.5° grid convergence applied and shifts the well survey into Grid North, but the Azimuth VS is still in True North.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425033810/2.png?version=2&modificationDate=1639598928258&cacheVersion=1&api=v2&width=451&height=399)

This well has a +1.5° grid convergence applied, and the -1.5° Azimuth VS correction has now been applied to equal 324.5°. Both the well and VS azimuth line are now in Grid North.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425033810/3.png?version=1&modificationDate=1639598940950&cacheVersion=1&api=v2&width=451&height=399)