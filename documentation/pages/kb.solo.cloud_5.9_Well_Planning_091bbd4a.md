# ROGII | Help Resources

Source: https://kb.solo.cloud/5.9+Well+Planning?updated_at=1766074411909

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [5. Modes & Modules](/5.+Modes+Modules)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

5.9 Well Planning

# Introduction

We are excited to announce an innovative update to StarSteer 2023.1: **Well Planning Mode**. This new feature is designed to make well planning faster and easier than ever before, making it an indispensable tool for engineers and drilling professionals.

---

# Well planning mode toolbar

---

# Well planning in Map View

These sticks are accompanied by a detailed spreadsheet containing SHL, LP, WP, and TD data. **As of StarSteer version 2025.2, the sticks are visualized with their trajectories**. The spreadsheet allows for manual adjustment of stick properties, offering greater control and accuracy during the planning process. SHL coordinates (X, Y) and TVDSS values can be edited for each stick to better align with the planned well paths. LP and TD values are automatically calculated based on parameters like length, width, azimuth, and TVDSS set in the top ribbon, but these, along with other characteristics (such as X, Y, inclination, and point type), can also be manually modified in the spreadsheet. For the stick’s trajectory data, you can now choose how the trajectory passes through the **Landing Point (LP)** and **Way Points (WP)** using one of the following three options:

* **Honor Pre**: The trajectory will pass through the waypoint following the preceding stick segment.
* **Honor Post**: The trajectory will pass through the waypoint following the subsequent stick segment.
* **Smooth**: The trajectory will smoothly pass through the waypoint, creating a continuous curve between stick segments.  
  **DLS** can also be manually edited for each waypoint, offering greater control over the well path.

![image-20250902-120757.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/image-20250902-120757.png?version=1&modificationDate=1756814879499&cacheVersion=1&api=v2&width=343&height=336)

![image-20250903-112306.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/image-20250903-112306.png?version=1&modificationDate=1756898588481&cacheVersion=1&api=v2&width=904&height=255)

![image-20250902-120627.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/image-20250902-120627.png?version=1&modificationDate=1756814789429&cacheVersion=1&api=v2&width=643&height=293)

Sticks are not just static objects. They can be converted into an empty well with a target line for viewing in the cross-section:

1. Expand **Pad1** folder, created in the previous steps
2. Select all sticks with Shift.
3. Right click on it and select **Create wells** or click on Create Well in the stick format tab.
4. New wells will be created in **Wells** folder.

   ![image-20250902-122211.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/image-20250902-122211.png?version=1&modificationDate=1756815734190&cacheVersion=1&api=v2&width=355&height=174)

**You can also create a well from only one stick.**

![image-20250903-112703.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/image-20250903-112703.png?version=1&modificationDate=1756898825035&cacheVersion=1&api=v2&width=287&height=243)

#### **As of StarSteer version 2025.2, when you create a well from the stick, it will automatically include a well plan and target line. Therefore, you no longer need to follow the steps outlined below.**

![image-20250907-093640.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/image-20250907-093640.png?version=1&modificationDate=1757237802634&cacheVersion=1&api=v2&width=1246&height=615)

Once wells have been created from Sticks, They can be made into Well Plans and modified while in the Geosteering Window. Right click on the Stick name under Wells in the Object Tree. Create a new Well Plan.

Once a Well Plan has been created, it can be edited using the Target Line called Stick 1. Enter GeoSteering Mode:

1. With the Target Line (Stick 1 here) highlighted go to the Target Line Format tab
2. Left-click Edit Target
3. Under Well Plan drop down menu, Select Well Plan previously created
4. Continue to Append while moving through the lateral.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Target%20line.gif?version=1&modificationDate=1696537127890&cacheVersion=1&api=v2&width=1286&height=720)

In the newly created well you can also import trajectory by right clicking on the well and selecting import trajectory.

The target line data can be easily exported into a text file for sharing. Right click on stick 1 target line and click export to save the data in text file.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Well%20plan.png?version=1&modificationDate=1696525234231&cacheVersion=1&api=v2&width=453&height=235)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/image-20231005-200323.png?version=1&modificationDate=1696536209027&cacheVersion=1&api=v2&width=594&height=344)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/image-20231005-173128.png?version=1&modificationDate=1696527094679&cacheVersion=1&api=v2&width=371&height=380)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/image-20231005-185620.png?version=1&modificationDate=1696532185592&cacheVersion=1&api=v2&width=326&height=328)

Future releases will continue to expand the capabilities of the **Well Planning Mode**. We are currently developing editing tools that can be used in both the map view and the cross-section. Additionally, we are working on incorporating more operations to make the **Well Planning Mode** even more comprehensive and versatile.

# Area Polygons

After creating an Area, the well-planning area and buffer zone are saved as a polygon when generating sticks.

![Area Polygon.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Area%20Polygon.png?version=1&modificationDate=1766074767564&cacheVersion=1&api=v2&width=284&height=351)

# Save and Load Areas

After creating New Area, the Area can be Saved as a \*.sswparea file, which can then be loaded for future planning of pads with the same parameters.

1. Open a Map View, enter Well Planning Mode, and Set all Parameters for the area as in instructions above.
2. Click New Area
3. Click Save Area
4. To Load an Area, click Load Area

![Save and Load Area.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Save%20and%20Load%20Area.png?version=1&modificationDate=1766074394509&cacheVersion=1&api=v2&width=470&height=364)

---

# Multi-lateral Stick Planning

Quickly create complex well designs, ideal for fish-bone and pitchfork pads.

•Child sticks inherit updates when the main stick is edited.

•Display and edit sticks directly in Slice, Map, or Geosteering Views.

•Instantly convert any stick into a full well plan.

## Pitchfork Design

Create pitchfork designs from multiple sticks. Add sticks individually, then connect to a parent stick.

Open a Map View window, then enter Well Planning Mode.

1. Create a new pad area (or individually create new sticks). Ensure all buffer, spacing, stick count, etc settings are correct as per instructions above.
2. Click the blue checkmark to set sticks and area

![Step 1-2 Pitchfork.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Step%201-2%20Pitchfork.png?version=1&modificationDate=1765922237663&cacheVersion=1&api=v2&width=566&height=513)

3. Select your parent stick you want to use as the Surface Hole Location (SHL)
4. Click Edit Stick
5. Click and move the orange circle to your SHL, then double click

![Step 3-5 Pitchfork.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Step%203-5%20Pitchfork.png?version=1&modificationDate=1765922501665&cacheVersion=1&api=v2&width=542&height=555)

6. Select a stick to become a child stick, in the object tree
7. Click Edit Stick
8. Turn on DLS and set DLS angle
9. Click the white circle and move to pivot point
10. Click the orange circle, and drag over to parent stick to set Tie in point

![Step 6-10 Pitchfork.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Step%206-10%20Pitchfork.png?version=1&modificationDate=1765923116552&cacheVersion=1&api=v2&width=530&height=667)

11. Once connected to Parent Stick, it will show in the object tree under the Parent Stick as a Child Stick
12. Set the Dog Leg algorithm by right clicking on waypoints

![Step 11-12 Pitchfork.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Step%2011-12%20Pitchfork.png?version=1&modificationDate=1765923263078&cacheVersion=1&api=v2&width=530&height=667)

13. Repeat Steps 6-12 for all other sticks

![Step 13 Pitchfork.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Step%2013%20Pitchfork.png?version=1&modificationDate=1765923491450&cacheVersion=1&api=v2&width=530&height=666)

## Fishbone Design

Create fishbone designs from multiple sticks. Add sticks individually, or bulk create.

Open a Map View window, then enter Well Planning Mode.

1. Right click Stick>New Stick

![Fishbone Step 1.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Fishbone%20Step%201.png?version=1&modificationDate=1765990520227&cacheVersion=1&api=v2&width=344&height=343)

2. Select Stick in Object Tree
3. Navigate to the “Operations” Tab
4. Set all parameters for the Fishbone.

* Select Start Point (Landing Point (LP) or Total Depth (TD)) and Offset Distance
* Select End Point (Landing Point (LP) or Total Depth (TD)) and Offset Distance
* Set Length of Stick
* Set Delta Azimuth for each stick of the Fishbone
* Set Sticks Count and Spacing

5. Click Create Fishbones

![Fishbone Step 2-5.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Fishbone%20Step%202-5.png?version=1&modificationDate=1765990908110&cacheVersion=1&api=v2&width=606&height=274)

6. Fishbone sticks are created under the Parent stick in the Object Tree and are directly editable when selected

![Fishbone Step 6.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4080763190/Fishbone%20Step%206.png?version=1&modificationDate=1765991051631&cacheVersion=1&api=v2&width=490&height=493)