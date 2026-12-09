# ROGII | Help Resources

Source: https://kb.solo.cloud/2.7+Horizons

# **Horizons Overview**

**Horizons** are an extrapolation of the **tops** from the **typewell** log. During the interpretation process (geosteering), the horizons are divided into multiple smaller sections and adjusted to create a geosteering model.

While horizons are initially set to the same position as the corresponding tops, the horizons can be moved and edited independently of the top.

**Display options:** Horizons are displayed in the [Geosteering Cross-section](/1.2+Windows#GeosteeringWindow)/[3D View](/1.2+Windows#3DView). and vertical track.

A detailed description of importing horizons by way of topsets can be found in [Section 3.6](/3.6+Topset). A detailed description of exporting horizons can be found in [Section 4.4](/4.4+Horizons).

---

# **Create Horizons**

Horizons can be created from Typewell's tops, lateral Well's tops or from scratch in the interpretation.

* **Create a horizon from a Typewell's tops:** go to Object Tree > Typewells folder > select the Typewell > Topset **>**mouse right click on the typewell's top > select *Create horizons* and select from **Parallel** or **Base on Grids** horizons.

* **Create a horizon(s) from a lateral Well's tops:** go to Object Tree > Wells folder > select the well  > mouse right click Well's Top set > *Create horizons.*

* **Create a new horizon without a corresponding top:** > mouse right click Interpretation *>* New *> Horizon.*

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202023-12-25%20065941.png?version=3&modificationDate=1703696149879&cacheVersion=1&api=v2&width=400)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202024-01-08%20090056.png?version=2&modificationDate=1704726196333&cacheVersion=1&api=v2&width=400&height=218)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202024-01-09%20085219.png?version=1&modificationDate=1704812292815&cacheVersion=1&api=v2&width=474&height=163)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202024-01-08%20090554.png?version=1&modificationDate=1704726626245&cacheVersion=1&api=v2&width=1280&height=613)

---

## **Creating Horizons - Parallel**

This function creates horizons parallel to each other.

* Object Tree > Typewells folder > select the Typewell > Topset **>**mouse right click on the typewell's top > select Create horizons *>* **Parallel**

* The new parallel horizons will appear under Object Tree > Wells folder> find the active *well* > *Interpretation*.

**Note:** If they (the horizons) do not appear, go to Object Tree > Wells folder > find the active *well* > expand the active *Interpretation* > toggle the **new horizons** to be displayed in the cross-section view.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Untitled.png?version=1&modificationDate=1703696593184&cacheVersion=1&api=v2&width=365&height=249)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202023-12-24%20090542.png?version=2&modificationDate=1704487863634&cacheVersion=1&api=v2&width=600&height=342)

---

## **Creating Horizons - Based on Grids**

 For your pre-drill model, you can now easily create horizons  based on the dips from the grids. This feature allows you to match tops with grids and create horizons beyond trajectory.

* Object Tree > Typewells folder > select the Typewell > Topset **>**mouse right click on the typewell's top > select Create horizons *>* **Based on Grid.**

The Create Horizons Based on Grids window appear.

**Match Tops and grids column:** this column display all the tops inside the selected Topset from the typewell in stratigraphic order.

**Grids column:** to display the grids created or imported to the project.

**Extend by:** extend the horizons to a selected distance.

**Create and Replace:** to create the Based Grid horizon(s).

To add *Grids* to the Grids column:

* Go to Object Tree > *Grids* folder > select the grid > mouse left click > drag and drop next to Top name on the Grids column.

Repeat the process and match the grids with the tops.

* After adding the grids > click *Create and Replace.*

The new **Horizons Based** **on Grids** will appear under Object Tree > Wells folder > active well > interpretation.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202024-01-05%20144510.png?version=1&modificationDate=1704487562048&cacheVersion=1&api=v2&width=400&height=177)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202024-01-05%20144711.png?version=1&modificationDate=1704487667516&cacheVersion=1&api=v2&width=366&height=391)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202024-01-05%20103752.png?version=1&modificationDate=1704472742052&cacheVersion=1&api=v2&width=550&height=336)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/image2024-1-5_14-38-10.png?version=1&modificationDate=1704487090618&cacheVersion=1&api=v2&width=500&height=313)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/image2024-1-5_14-34-22.png?version=1&modificationDate=1704486863439&cacheVersion=1&api=v2&width=600&height=355)

---

## **Notes**

* If a top is not matched with a grid and it is located between two selected grids, the software will automatically ***Interpolated*** the top.

* If a top is not matched with a grid and it is not located between two selected grids, the software will display the grid as a ***Parallel.***

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202023-12-24%20084058.png?version=2&modificationDate=1703698271179&cacheVersion=1&api=v2&width=366&height=388)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202023-12-24%20090229.png?version=1&modificationDate=1703698418589&cacheVersion=1&api=v2&width=366&height=384)

---

## **Deleting a Grid and Turning off Tops from the Horizons Based on Grids window**

* **Deleting a Grid:** To delete a grid from the list > highlight the grid name and click on the red delete circle.

* **Turning off a Top:** Uncheck any top from the Top column by clicking on the check mark next to the top name and that specific horizon will not be created.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202023-12-24%20084437.png?version=1&modificationDate=1703698665589&cacheVersion=1&api=v2&width=366&height=385)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202023-12-28%20102343.png?version=1&modificationDate=1703780732855&cacheVersion=1&api=v2&width=366&height=389)

---

## **Extend by**

Extend the horizons to a selected distance in the interpretation.

* While selecting an *Extend by* value form the drop list: If the grid does not cover the interpretation, a warning icon might appear next to the grid name.
* Readjust the *Extend by* value and the warning icon will disappear.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Screenshot%202023-12-24%20085740.png?version=1&modificationDate=1703698813877&cacheVersion=1&api=v2&width=400&height=288)

---

# **Edit a Horizon**

To edit a horizon, the user must be in Geosteering mode. Either right-click on the horizon in the object tree and select "Edit horizon" in the context menu, or when the horizon is highlighted in the object tree, click "Edit horizon" in the Horizon Format tab. (pictured below)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/image2020-9-8_14-52-35.png?version=1&modificationDate=1599598356704&cacheVersion=1&api=v2&width=762&height=127)

Once in the Edit horizon mode, move the cursor to the vertical track, where the new stratigraphic location for the horizon can be chosen.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/moving%20a%20horizon.png?version=1&modificationDate=1524764994202&cacheVersion=1&api=v2&width=238&height=249)

### **Deleting a Horizon**

To delete a horizon, simply right-click on the horizon in the Object tree and select "Delete"

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/image2020-9-8_14-53-36.png?version=1&modificationDate=1599598417512&cacheVersion=1&api=v2&width=330&height=399)

---

# **Starred Horizons**

Users can assign a starred top/center/bottom for horizons in any interpretations so that they are easier to identify. For more information on starred objects, please click here: [2.22 starred objects](/2.22+Starred+Objects).

![Set Starred Horizon.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/Set%20Starred%20Horizon.png?version=1&modificationDate=1758306834279&cacheVersion=1&api=v2&width=510&height=482)

---

# **The Horizon Format Tab**

The **Horizon Format** tab becomes active when a horizon is selected in the [Object Tree](/1.1+Object+Tree).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/image2020-9-8_14-54-17.png?version=1&modificationDate=1599598458309&cacheVersion=1&api=v2&width=762&height=127)

**Format**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/image2020-9-8_14-55-32.png?version=1&modificationDate=1599598534338&cacheVersion=1&api=v2&width=233&height=102)

**Line:** Change the color of the horizon.   
**Fill:** Add a colored fill beneath the selected horizon; or, if multiple horizons are selected, between the horizons.  
**Pattern:**Add a patterned fill beneath the selected horizon; or, if multiple horizons are selected, between the horizons.   
**Font Size:**Change the font size of the horizon label on the cross section and vertical track.   
**Label:**Add or remove the horizon label from the cross-section and vertical track.   
**Left:**Position the formation label on the left of the cross-section window.   
**Right:** Position the formation label on the right of the cross section window.

**Edit**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/image2020-9-8_14-55-54.png?version=1&modificationDate=1599598556064&cacheVersion=1&api=v2&width=106&height=101)

**Edit horizon:** (Geosteering mode only) Use to adjust the location of the horizon.  
**Set as 0 TVT:** (Typewell Referencing/Geosteering mode only) Sets the TVT scale in the vertical track to TVT=0 at the specific horizon.

**Typelog fill**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/image2020-9-8_14-56-16.png?version=1&modificationDate=1599598577583&cacheVersion=1&api=v2&width=171&height=100)

**Typelog fill:** Choose which log to fill with a palette.   
**Palette:** Fill the chosen log with a color palette.

**Fill editing**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/image2020-9-8_14-56-33.png?version=1&modificationDate=1599598595564&cacheVersion=1&api=v2&width=180&height=101)

**Lightness:** Adjust the brightness of the fill.  
**Transparency:** Adjust the transparency of the fill.

**Convert**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/417529880/convert.png?version=2&modificationDate=1524761498281&cacheVersion=1&api=v2&width=90&height=97)

**To points:** Converts the chosen horizon to a set of points, which are automatically placed in "**Polygons**". Used when creating maps/grids, see [Section 5.4](/5.6+Mapping) for details on using this function.