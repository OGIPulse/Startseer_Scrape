# ROGII | Help Resources

Source: https://kb.solo.cloud/6.1+Pseudo+Typewell

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [6. Additional Features](/6.+Additional+Features)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

6.1 Pseudo Typewell

A Pseudo Typewell is a vertical TVD log constructed based on the geosteering interpretation of a lateral well. It is typically used as a Typewell to steer other wells in the area if there are no vertical pilot holes or the existing pilot holes have poor correlation with laterals. This will increase geosteering efficiency and may eliminate the requirement of drilling a pilot hole.

---

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/735838277/pseudo%20typewell%20set%20up.png?version=1&modificationDate=1659381039577&cacheVersion=1&api=v2&width=1000&height=553)

To create a Pseudo Typewell, you must be in Geosteering mode and well must be active.

**************Step 1**************: In the Object Tree, select the log from the geosteered lateral which you wish to use in creating the pseudo typewell.

**************Step 2**************: Go to the Operations Tab and select "Pseudo Typelog".  You will have a few different options in creating the Pseudo Typewell

**************Step 3**************: You can use displayed segments only in the creation of the typelog (deactivated segments will not be included).  Alternatively, you can set it to include all segments.

**Step 4**: If you've used the Thickness Change tool in your geosteering interpretation, you can toggle StarSteer to use either the thickness values from the active segment, or the typewell when creating the topset for the new pseudo typewell.

**Step 5**: Determine the log sampling rate.  This will usually default to 1'.

## **Thickness From Typewell vs. Thickness From Active Segment**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/735838277/PS%20TW%20with%20thickness%20change.png?version=1&modificationDate=1659626988262&cacheVersion=1&api=v2)

The recommended workflow is to create the pseudo log to the deepest part of the well and to not include any data after that point.  This is easy for toe-up wells as you can typically deactivate all segments after the land point.  Ultimately, you want the correlation to look as clean as possible as wrapped log values will be averaged together.

Sampling rate is typically 1.0 for projects in feet and as low as ~0.2 for metric projects. If the sampling rate is too high, there will not be enough data to form a complete psuedo log and gaps will form in the log. If the sampling rate is too low, the resolution of the data will be lower. You may need to make a few logs to find the best combination for your data set. Additionally, the gap fill feature in the top log format tab can be used to interpolate through small gaps of data.

---

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/735838277/pseudo%20typewell%20completed.png?version=1&modificationDate=1659381730999&cacheVersion=1&api=v2&width=1000&height=551)

The newly created Pseudo Typewell will be added into the Object Tree and can now be used to geosteer subsequent wells. The KB, API, Operator, Convergence Angle and SHL will be inherited from the parent well.

---

# Creating a Pseudo Typewell from Multiple Logs

Creating a Pseudo Typewell from multiple logs is very similar to the process described above. The added benefit of creating a Pseudo Typewell from multiple logs contained within a well, is that we can directly compare and land our wells based on multiple different parameters.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/735838277/pseudo%20typewell%20set%20up%20(multiple).png?version=1&modificationDate=1659383399944&cacheVersion=1&api=v2&width=1000&height=554)

To create a Pseudo Typewell from multiple logs, you must be in Geosteering mode.

**************Step 1**************: The process is the same for creating a single-log pseudo typewell.  Simple use the CRTL key to select multiple logs in the Object Tree.

---

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/735838277/pseudo%20typewell%20completed%20(multiple).png?version=2&modificationDate=1659383562606&cacheVersion=1&api=v2&width=1000&height=553)

The newly created Pseudo Typewell will be added into the Object Tree and can now be used to geosteer subsequent wells. As described above the KB, API, Operator, Convergence Angle and SHL will all be inherited from the parent well.