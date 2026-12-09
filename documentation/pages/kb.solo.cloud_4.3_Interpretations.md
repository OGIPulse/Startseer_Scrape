# ROGII | Help Resources

Source: https://kb.solo.cloud/4.3+Interpretations

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [4. Data Export](/4.+Data+Export)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

4.3 Interpretations

# **Interpretation Overview**

Interpretation export includes the geometry of horizons interpreted during geosteering (horizon TVD, dip, faults etc.) and log values at a specific MD. Five different interpretation export formats exist- Horizons, Faults, PETRA repeated tops, Detailed Interpretation and Interpretation. Exported interpretations can be shared with other StarSteer users (\*.ssinterp) or can be exported into other software in generic file format (\*.txt) for further analysis. For more information on interpretations see [Section 2.3](/2.3+Interpretation). For more information on importing interpretations see [Section 3.7](/3.7+Interpretations).

---

# Generic Interpretation Export

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425099339/Interpretation%20export.png?version=1&modificationDate=1599679375459&cacheVersion=1&api=v2&width=392&height=400)

**.**

**.**

********Step 1/2/3******:**Select the well and right click on selected interpretation > Export.

  
  

---

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425099339/Interpretation%20export%202.png?version=1&modificationDate=1599679385789&cacheVersion=1&api=v2&width=499&height=400)

********Step 4******:** Select "Save as type". *See below for more information file types.*

********Step 5******:** Assign interpretation name and save.

**Folders in (****.****ssinterp)** **are maintained.**

---

# Exporting Horizons (\*.txt)

Please refer to [Section 4.3](/4.4+Horizons) for more detailed information regarding exporting horizons.

# 

*Horizons.txt file example*

---

# Exporting Faults (\*.txt)

Please refer to [Section 4.5](/4.5+Faults) for more detailed information regarding exporting faults.

# 

*Faults.txt file example*

---

# Exporting Petra Repeated Tops (\*.ppf)

Geosteering interpretations can be exported into Petra as Petra Repeated Tops. To import this data into Petra:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425099339/image2018-11-22_22-14-33.png?version=1&modificationDate=1542950077872&cacheVersion=1&api=v2&width=885&height=400)

************Step 1**********:** Open Petra and select Project → Import → PETRA Project File (\*.ppf).

************Step 2**********:** Browse to find the file.

************Step 3**********:** Check either "Create new well" or "Update selected wells".

********Step 4******:** Check "Fm Tops".

********Step 5******:** Click OK.

---

# Exporting Detailed Interpretation (.txt)

The detailed interpretation format provides the interpretation data at every 1 unit (foot/meter) MD. This includes all log values for logs that are checked on for the corresponding well, the well survey information, its offset data, and depths for the horizons displayed in the cross-section.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425099339/image2018-5-3_10-3-45.png?version=1&modificationDate=1525352627859&cacheVersion=1&api=v2&width=1084&height=400)

---

# Exporting Interpretation Statistics (\*.txt)

The Interpretation Statistic format provides information on the wellbore's position within each instance within a specific zone based on the interpretation, as well as how/ what direction the wellbore entered said zone.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/425099339/IS1.png?version=1&modificationDate=1568139932724&cacheVersion=1&api=v2&width=529&height=250)

---

# Exporting Interpretations (\*.ssinterp)

Easily transfer individual geosteering interpretations with small file sizes to colleagues via email. This file type is used to export an interpretation created in StarSteer into another StarSteer project. This option is often used if two users are working on the same project, on different computers (such as a day and night hand).