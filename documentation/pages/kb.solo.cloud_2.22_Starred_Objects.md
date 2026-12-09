# ROGII | Help Resources

Source: https://kb.solo.cloud/2.22+Starred+Objects

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [2. Objects](/2.+Objects)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

2.22 Starred Objects

# **Starred Objects Overview**

**What are they?**

Objects such as Interpretations, Well Plans, Topsets, and Target Lines can be Starred to stay accessible in your object tree at all times.  A Typewell that consists of a Topset with tops at the same TVTs as the active interpretation will automatically be Starred.  Starred objects help users quickly understand which objects are of interest while working either in a local project or Solo. They can also be easily referenced and accessed within a Python script. 

**Display options:** Starred Objects (denoted with a star icon) can be displayed in the [Geosteering Cross-section](/1.2+Windows#GeosteeringWindow) or [Map View](/1.2+Windows#MapView).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2969239853/starred.png?version=3&modificationDate=1618250758845&cacheVersion=1&api=v2&width=324&height=130)

---

# **Set Starred Objects for Well Plans and Target Lines**

Starred objects defined for well plans and target lines are defined in the object tree. Simply right-click on an object and Set starred.

* **Step 1:** Select object in Object Tree
* **Step 2:** Right-click object, choose Set starred

**Using Solo?**Starred Objects let viewers easily recognize which interpretations, plans, and targets to pay attention to.

# **Set Starred Objects for Interpretations (Horizons) and Typewell Topsets**

Starred objects for interpretations (horizons) and typewell topsets are defined in the object tree. However, users are able to further define a starred top, center and bottom.

* **Step 1:** Select object in Object Tree
* **Step 2:** Right-click object, choose:
  + Set starred:
    - set top target
    - set center target
    - set bottom target

**Note:** Only 1 starred top/center/bottom target per interpretation and 1 starred top/center/bottom for each typewell's topset.

To un-do a starred selection, repeat the above steps and select Reset starred or Reset top/center/bottom target.

Starred objects for Horizons and Tops will have their own assigned Starred icon in the cross-section view.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2969239853/Set%20starred.png?version=3&modificationDate=1618263944815&cacheVersion=1&api=v2&width=403&height=400)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2969239853/image2022-7-28_14-1-42.png?version=1&modificationDate=1659038504457&cacheVersion=1&api=v2&width=404&height=279)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2969239853/image2022-7-28_14-12-26.png?version=1&modificationDate=1659039148645&cacheVersion=1&api=v2&width=314&height=249)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2969239853/image2022-7-28_14-12-44.png?version=1&modificationDate=1659039166518&cacheVersion=1&api=v2&width=202&height=391)

---

# **Displaying Starred Objects**

Starred object will be displayed with a Star icon in cross-section and map view. This helps the user quickly reference which object is relevant. In a cloud environment, this is especially helpful when dealing with multiple interpretations, well plans, and target lines from different users.

Is your starred object displaying in one window, but not another? For example, if your starred target line is displayed in the cross-section view, but not in the map window, ensure you have activated the map window (by clicking somewhere inside the window), then revisit your object tree to see what objects are turned on. The object tree acts independently between each window so that the view in each one can be different.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2969239853/Starred%20Objects%202%20Full.png?version=1&modificationDate=1649893192783&cacheVersion=1&api=v2&width=667&height=400)

---

# **Python Syntax**

Starred objects can now be called upon and easily referenced in a Python script.

In the Python Editor window, the Syntax Folder contains each type of StarSteer Object that can be called upon when writing new scripts. When writing a custom script, the Syntax Folder tells us how we can call upon certain objects.

In this example, we want to find out how to call on our Starred Interpretation.

* **Step 1:** Select the object of interest in the Syntax Folder (ie. Interpretations).
* **Step 2:** Locate the variable of interest. In this example, 'Starred' is the proper syntax for calling on your starred interpretation.

For more information on Syntax and the Python Editor, see [Section 6.3 Python Calculator](/6.3+Python+Calculator).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2969239853/python%20syntax.png?version=3&modificationDate=1618335872128&cacheVersion=1&api=v2&width=668&height=400)