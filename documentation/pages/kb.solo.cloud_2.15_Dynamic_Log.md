# ROGII | Help Resources

Source: https://kb.solo.cloud/2.15+Dynamic+Log

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [2. Objects](/2.+Objects)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

2.15 Dynamic Log

# **Dynamic Logs Overview**

A Dynamic log is a projection of the [Typewell](/2.4+Typewell) along the lateral. The projection is calculated according to the active geosteering interpretation. Any logs from the Typewell can be projected along the lateral. The GR log can be projected as a cross-check to the geosteering interpretation; Sw, Porosity or any other log can be projected to estimate reservoir properties along the wellbore to optimize well placement and completion design.

**Display options:** Dynamic logs are displayed in the horizontal track.

---

# **Creating a Dynamic Log**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259182/image2020-9-8_15-58-51.png?version=1&modificationDate=1599602332708&cacheVersion=1&api=v2&width=304&height=250)

To create a dynamic log, select the log from the typewell in the object tree and *right click→ Create dynamic* *log.*  
The resulting log will be located under the associated, active geosteering interpretation in the object tree.

**Creating static logs**: Dynamic logs can be converted into static logs for export. To create a static log, *right click → Create Log*on the dynamic log.

---

# **The Dynamic Log Format Tab**

The **Dynamic** **Log Format** tab becomes active when a dynamic log is selected in the Object Tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259182/image2020-9-8_15-59-24.png?version=1&modificationDate=1599602366257&cacheVersion=1&api=v2)

**Format**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259182/image2020-9-8_16-0-4.png?version=1&modificationDate=1599602406370&cacheVersion=1&api=v2)

**Line:** Changes the color of the selected curve.  
**Scale:**Set the lower and upper limits of the log's scale.   
**Reset min/max:**Reset the log's scale to original settings.    
**Log scale:**Use logarithmic scale.

---

**Display MD range**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259182/image2020-9-8_16-16-57.png?version=1&modificationDate=1599603418890&cacheVersion=1&api=v2)

**This section is for restricting which segments of the log are visible.****Min:** Set the lower boundary of displayed log.  
**Max:** Set the upper boundary of displayed log.  
**Reset MD range:** Reset to original settings.

---

**Filter**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259182/image2020-9-8_16-17-15.png?version=1&modificationDate=1599603437124&cacheVersion=1&api=v2)

**These options are very useful for cleaning up dirty logs, particularly as they are being streamed in via WITSML.  
Despiking:** Visually decrease the amplitude of the log signature's spikes by applying a moving median filter.  
**Averaging:** Smooths the curve to reduce the amount of noise on the log by applying a moving mean filter.  
**Inclination dependent filter:** Removes the filter in the vertical section and gradually increases the amount of filtering as the inclination increases.