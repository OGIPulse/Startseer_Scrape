# ROGII | Help Resources

Source: https://kb.solo.cloud/3.+Geosteering+with+Image+Logs

[StarSteer /](/StarSteer) [Best Geosteering Practices /](/Best+Geosteering+Practices) [Geosteering Articles](/Geosteering+Articles)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

3. Geosteering with Image Logs

# **Introduction:**

In complex plays, it is sometimes necessary to collect more data than simple gamma ray and gas logs to effectively geosteer the well. One additional dataset of great help are MWD image logs. Essentially these image logs record a specific attribute (e.g. gamma ray, density) around the entire wellbore to give a full 3D representation of the surrounding formation. Image logs can range from simple 2 channels (Up and Down) all the way to high resolution 32 or more channel logs. These individual channels can be interpolated to create a full 3D representation. This data can also be referred to “azimuthal data”.

MWD image logs should not be confused with FMI (or similar) logs that are recorded on the tool’s memory and only available post drill. Although these image logs can often be much higher resolution than what can be transmitted in real time, they are not helpful for decision making while geosteering and are mainly used for post drill analysis.

# **When to use image logs?**

As mentioned, image logs can help tremendously in complex geology. They can help identify faults, facies and stratigraphy changes. Their ability to provide a full 3D view of the formation is much more accurate at determining the actual bed dip than a simple typelog correlation (as this assumes a homogenous, laterally continuous formation). However, if the well stays within the target or in a thick homogenous section then it can prove difficult to interpret image log characters

# **Image Logs in StarSteer**

StarSteer allows users to incorporate a wide variety of image logs to help guide the wellbore. It provides the flexibility to load image logs with any number of channels. Not only can the image log be visualized but their signature can be interpreted to calculate the formations apparent bed dip. In the following sections we will cover one possible workflow of how image logs can be used while geosteering.

* [Click here for more information on the Image Log Object](/2.11+Image+Logs)
* [Click here to learn how to import Image Logs](/3.9+Image+logs)
* [Click here to learn how to interpret Image Logs](/5.5+Image+Log+Interpretation)

# **Representing 3D Image Logs on a 2D Surface**

The simplest image log consists of only an up and down channel. Even the little additional data provided here over a simple 1D log allows a geologist to easily determine if the wellbore is cutting up or down a formation.

Before discussing interpretation, we need to understand how the 3D image log data is presented on a 2D surface (computer screen). Image logs in the horizontal are usually displayed adjacent to the wellbore in a separate track. To get to this display, the image log is “cut” open at the very top (see diagram on right) and then unrolled until it is flat. At this point it is rotated to fit along the wellbore trajectory.

In the example of a 4 channel (Up, Down, Left, Right) image log, the Up channel is cut in half. This means that when viewing the image log on a 2D screen, half of the Up channel actually appears at the top and the other at the bottom (see diagram). The Down channel (or the bottom channel) is resting on the formation due to gravity and thus has the best measurement and is displayed in the center of the image log representation.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382547471/ImageLogCut.png?version=1&modificationDate=1557539954387&cacheVersion=1&api=v2&width=400&height=487)

# **Interpreting Image Logs**

Now that we understand the representation of image logs we can discuss interpreting bed dips. Imagine a dipping bed that is drilled through (see diagram on the right). The drill bit and tool (blue) approaches the dipping bed. Once contact is made the top channel of the tool will read the formation property first. As we continue drilling, the bottom channel will read the same formation. If we project both of the penetration points (MD/VS value) to the appropriate track on the image log below we see how it forms a sinusoid.  These characters can tell a geologist the relationship between the wellbore and the formation (see image right bottom).

* Frown Signal: Wellbore is cutting down formation
* Smile Signal: Wellbore is cutting up formation
* Bullseye Signal: Wellbore barely touched the formation with the bottom channel and then came back up
* RailRoad Tracks: Wellbore is paralleling the formation

These signals give basic qualitative information to the geologist. However, as we have the actual inclination/azimuth of the wellbore, the wellbore diameter and the amplitude of each sinusoid we can calculate both the real dip/dip azimuth as well as the apparent dip/azimuth. StarSteer automatically calculates this for you as you interpret the signature

# **How to use Image Logs?**

                In StarSteer we have a separate mode for Image Log Interpretation. When using MWD image logs to geosteer we will be switching between the Geosteering and the Image Log Interpretation mode. Once a new signature appears on the image log, interpret it, check the calculated bed dip and QC if it matches your typelog correlation apparent dip. There may be small discrepancies. If there is a large difference between the two values and both datasets are very confident this could indicate a thickness change in the formation.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382547471/ImageLogDirection.png?version=2&modificationDate=1557540337458&cacheVersion=1&api=v2&width=400&height=373)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382547471/ImageLog.png?version=2&modificationDate=1557540265662&cacheVersion=1&api=v2&width=400&height=337)