# ROGII | Help Resources

Source: https://kb.solo.cloud/2.19+Earth+Model+EM

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [2. Objects](/2.+Objects)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

2.19 Earth Model (EM)

# **Earth Model Overview**

Earth Model (EM) is an object embedded under an interpretation and mainly is used for Resistivity Forward Modeling. Basically it consists of layers of different thicknesses and Resistivity values that are populated along horizons.

It becomes available only in StarSteer with the Licence for Resistivity Module. Once you have entered Resistivity mode, the Earth Model is embedded under the active interpretation. Only one Earth model can be stored in each Interpretation.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2283635166/image-20200917-212301.png?version=1&modificationDate=1600377783906&cacheVersion=1&api=v2)

The Earth Model can be filled with layers of different resistivity values either:

1. through the Log Squaring sub-mode
2. manually (in EM spreadsheet)
3. interactively using EM log in vertical track

These options in details can be checked in this section:[5.4 Resistivity](/5.4+Resistivity)

---

# **Earth Model Format Tab**

The **EM Format**tab becomes active when an EM is selected in the [Object Tree](/1.1+Object+Tree).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2283635166/image-20200917-212515.png?version=1&modificationDate=1600377917750&cacheVersion=1&api=v2&width=680&height=108)

## **Format**

**Line:**Changes the color, width and dashes of the selected curve.  
**Scale:**Set the lower and upper limits of the log's scale.  
**Reset min/max:**Reset the log's scale to original settings.  
**Log scale:**Use logarithmic scale.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2283635166/image-20200914-212514.png?version=1&modificationDate=1600118716537&cacheVersion=1&api=v2)

## **Fill**

**This section controls the EM's fill in TVT track**  
**Palette:**Uses a set color gradient based on fill settings.  
**Min/Max:**Defines the upper and lower limit for log values.   
**Reset MD range:**Resets MD min/max values to default.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2283635166/image-20200914-212713.png?version=1&modificationDate=1600118835263&cacheVersion=1&api=v2)

## **Fill In Track**

Toggles the EM fill on/off in the TVT track.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2283635166/image-20200914-212900.png?version=1&modificationDate=1600118941624&cacheVersion=1&api=v2)

## **Data**

**EM spreadsheet:** Access the raw data associated with the EM. See below for further details.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2283635166/image-20200914-212758.png?version=1&modificationDate=1600118879708&cacheVersion=1&api=v2)

## **Operations**

**Create Pseudo Typelog from active segment:**after you tweaked EM on a vertical track or in its spreadsheet, EM in any active segment can be turned in to a typewell to use for future wells for resistivity forward modeling. This option is only available when in Resistivity Mode and an active segment is selected.

This operation will create a psuedo typewell with resistivities along the left boundary of an active segment with a topset that consists of tops derived from intersections of horizons and left boundary of an active segment.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2283635166/image-20200917-210032.png?version=1&modificationDate=1600376434861&cacheVersion=1&api=v2&width=269&height=98)

## **EM Spreadsheet**

Earth Model spreadsheet consists of interpretation segments (right part of the spreadsheet)

Every segment will have its own thickness, Rh and Anisotropy.

You can select one or several segments and change the thicknesses, resistivity (Rh) or anisothropy values in appropriate cells for desired layers.

If you put the Thickness value with minus, it will change the layer thickness from its bottom. If you put the thickness values without minus, it will change the layer thickness from its top.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2283635166/Earth%2520Model%2520spreadsheet.png%3Fversion=1%26modificationDate=1588094452089%26cacheVersion=1%26api=v2?version=1&modificationDate=1600376245479&cacheVersion=1&api=v2)