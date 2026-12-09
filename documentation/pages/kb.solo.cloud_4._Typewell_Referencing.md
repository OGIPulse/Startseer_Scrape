# ROGII | Help Resources

Source: https://kb.solo.cloud/4.+Typewell+Referencing

# **Introduction**

---

In this section we'll go through the process of Typewell Referencing, which is a critical step prior to starting any Geosteering Interpretation. This process entails linking our Typewell(s) to our Horizontal Well and then establishing a reference point (usually a stratigraphic marker) which we will use as a datum to hang our interpretation from. The importance of this step is that it aligns the Typewell data with the Horizontal Well data on the True Vertical Thickness scale (TVT). Once we've done this we can then project the Tops from our Typewell onto the Vertical Section (VS) plane of our Horizontal Well (defined last section), which will help us visualize our target during the Geosteering process. If we skip this step we will be unable to project the tops from our Typewell to the correct depth relative to our Horizontal Well, making it very difficult to visualize our Geosteering Interpretation.

Much like the last section, this one will be broken up into two styles. **Blue**portions will detail the steps needed to complete the Typewell Referencing process for our Example Project. **Red**portions will take a broader view at the theory behind Typewell Referencing, why it's important, and how it affects the projection of our data onto our Geosteering cross-section. Again it is highly recommended to read through all sections, as having a fundamental understanding of how the Typewell data exists and is interpreted in space, relative to our Horizontal Well data, will make Geosteering in StarSteer much easier.

Before we begin, please ensure that you have all of the necessary data already loaded into your StarSteer Project. The data we need to have loaded in is a Well Trajectory and some form of MWD Log for our Horizontal Well (Gamma is most common), and Logs and Tops for our Typewell. If our Typewell is not vertical (as was the case in the example from the last section) we need to have trajectory data for our Typewell imported also.

Your Object Tree should look something like this (Fig.1):

![image-20250929-073442.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250929-073442.png?version=1&modificationDate=1759131285213&cacheVersion=1&api=v2&width=242&height=356)

# **Typewell Referencing (StarSteer 2025.1 and Before)**

# **Linking Typewells**

![image-20250929-073838.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250929-073838.png?version=1&modificationDate=1759131521017&cacheVersion=1&api=v2&width=600&height=364)![image-20250929-074326.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250929-074326.png?version=1&modificationDate=1759131809235&cacheVersion=1&api=v2&width=600&height=310)

The first thing we need to do for the Typewell Referencing process is link our Typewell to our Lateral Well, this is done in Typewell Referencing Mode:

**Step 1:** Click on the "Mode" Tab (Fig-2).

**Step 2:** Select "Typewell Referencing" (Fig-2) .

**Step 3:** Ensure that the Lateral Well and Typewell we are interested in are both Active. When a well is Active in StarSteer, it's name will be displayed in **bold** (Fig-3). In the case of our Example Project, we only have 1 Horizontal Well and 1 Typewell, so they will both be Active by default.

* If your project has multiple wells or typewells in the Object Tree, you can set a particular well to be Active by either double-clicking on it, or by right-clicking and selecting "Set active" (Fig-3).

**Step 4:**Select the "Link" button in the top banner - you'll notice the Typewell name now appears in Red in the Object Tree, and the Status in the top banner displays as "Linked" (Fig-4).

![image-20250929-074823.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250929-074823.png?version=1&modificationDate=1759132106104&cacheVersion=1&api=v2&width=600&height=269)

# **Project Organization**

---

This process of linking our Well and Typewell may feel like a fairly unnecessary step in the single well Example Project, but as you create your own larger projects, with numerous Horizontal Wells and Typewells, this allows you to keep track of which Typewell was used to steer each Horizontal Well. Further to this, when you wish to export wells and Geosteering Interpretations from your StarSteer project to share them with your colleagues, StarSteer will also export any "Linked" Typewells along with the Horizontal Well, keeping them together as a package.

It is also worth noting that StarSteer is a Multi-Well Geosteering environment, meaning we can link as many different Typewells as we want to each Horizontal Well to help enhance our Interpretation. Similarly, we can link the same Typewell to multiple Horizontal Wells and geosteer all of them using the same Typewell as a reference.

# **Setting the Typewell Shift and Creating Horizons**

---

![image-20250930-125239.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250930-125239.png?version=1&modificationDate=1759236763260&cacheVersion=1&api=v2&width=596&height=312)![image-20250930-125443.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250930-125443.png?version=1&modificationDate=1759236885402&cacheVersion=1&api=v2&width=596&height=312)![image-20250930-125524.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250930-125524.png?version=1&modificationDate=1759236926706&cacheVersion=1&api=v2&width=596&height=312)

In this next step, we'll be shifting the Typewell data to align with the Horizontal Well data in TVD. Ideally we want to find a good stratigraphic marker, or gamma signature, that is consistent in both our Well and our Typewell, and is also near our Target Zone for our Horizontal.

**Step 1:** In order to shift our Typewell data, use the left mouse button in the Vertical Track to click and drag the Typewell data. While shifting, you can continue to use your scroll wheel to zoom in and out of the track, and also click in the scroll wheel to pan up and down in order to help find a good correlation point. Be sure to also adjust your Log Scale and Log Format options (weight, style, etc.) in such a way that makes it easiest for you to correlate the 2 logs (Fig-6).

**Step 2:** Notice that as you shift your Typewell, the "Shift" value updates accordingly, keeping track of how much we've shifted the Typewell data relative to the Horizontal Well data in order to align them (Fig-5).

**Step 3:**Find a good gamma marker on which to hang the interpretation. Hint: For the Example Project, there are some good correlative markers between the PECAN\_GAP Top and the AUSTIN\_CHALK Top (Fig-6).

**Step 4:** Once your Typewell data is all lined up, you can right-click on the Topset in the Typewell and select "Create horizons" (Fig-7).

Any multiple of interpretations created for a single well will adopt the typewell shift and start interpretation point of the last active interpretation.

# **Spatial Relationship of Data**

---

# **A Note About Tops vs. Horizons**

---

# **Setting the Interpretation Start**

---

# **Typewell Referencing (Starting from StarSteer 2025.2)**

Starting from **StarSteer 2025.2**, the *Typewell Referencing* mode has been deprecated and is no longer part of the standard geosteering workflow. However, you can still follow the same steps previously used for typewell referencing:

# **Linking Typewells**

![image-20250930-130744.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250930-130744.png?version=1&modificationDate=1759237666573&cacheVersion=1&api=v2&width=596&height=312)

![image-20250930-130840.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250930-130840.png?version=1&modificationDate=1759237722896&cacheVersion=1&api=v2&width=596&height=312)

The first thing we need to do for the Typewell Referencing process is link our Typewell to our Lateral Well.

**Step 1:** Ensure that the Lateral Well we are interested in is Active. When a well is Active in StarSteer, it's name will be displayed in **bold** (Fig-2). In the case of our Example Project, we only have 1 Horizontal Well, so it will be Active by default.

* If your project has multiple wells in the Object Tree, you can set a particular well to be Active by either double-clicking on it, or by right-clicking and selecting "Set active".

**Step 2:**right-click on the desired typewell(s) in the **Object Tree** and select **"Link"** from the context menu. You'll notice the Typewell name now appears in Red in the Object Tree (Fig-3).

* This can be done for one or multiple typewells intended for geosteering log correlation, especially when using multiwell geosteering.

# **Setting the Typewell Shift and Creating Horizons**

![image-20250930-131004.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250930-131004.png?version=1&modificationDate=1759237807027&cacheVersion=1&api=v2&width=596&height=320)![image-20250930-131139.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250930-131139.png?version=1&modificationDate=1759237901520&cacheVersion=1&api=v2&width=596&height=312)![image-20250930-131241.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250930-131241.png?version=1&modificationDate=1759237964862&cacheVersion=1&api=v2&width=596&height=312)

n this next step, we'll be shifting the Typewell data to align with the Horizontal Well data in TVT. Ideally we want to find a good stratigraphic marker, or gamma signature, that is consistent in both our Well and our Typewell, and is also near our Target Zone for our Horizontal.

**Step 1:** To begin shifting our typewell, right-click on the vertical track that displays the two logs, from the lateral and the typewell and choose 'Typewell Shift' from the menu (Fig-4).

**Step 2:** In order to shift our Typewell data, use the left mouse button in the Vertical Track to click and drag the Typewell data. While shifting, you can continue to use your scroll wheel to zoom in and out of the track, and also click in the scroll wheel to pan up and down in order to help find a good correlation point. Be sure to also adjust your Log Scale and Log Format options (weight, style, etc.) in such a way that makes it easiest for you to correlate the 2 logs.

* Notice that you can check the shift value and edit it by tight click in the vertical track-> Set Typewell\_Surveys Shift (Fig-5).

**Step 3:**Find a good gamma marker on which to hang the interpretation. Hint: For the Example Project, there are some good correlative markers between the PECAN\_GAP Top and the CHALK Top (Fig-6).

**Step 4:** Once your Typewell data is all lined up, **switch to Geosteering Mode**. Then, right-click on the Topset within the Typewell and choose 'Create Horizons' (Fig-7).

![image-20250930-131344.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250930-131344.png?version=1&modificationDate=1759238027262&cacheVersion=1&api=v2&width=596&height=311)

# Setting the Interpretation Start

![image-20250930-131450.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20250930-131450.png?version=1&modificationDate=1759238092929&cacheVersion=1&api=v2&width=596&height=312)![image-20251001-065626.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009451049/image-20251001-065626.png?version=1&modificationDate=1759301792805&cacheVersion=1&api=v2&width=596&height=320)

The last thing we need to do before moving on to Geosteering is set our Interpretation Start.

**Step 1:** Right-click in the vertical track or the geosteering cross-section and choose "Set Interpretation Start" (Fig-8).

**Step 2:** On the Vertical Track, find the same spot you correlated in the previous step when setting your Shift, and Left-click to set your Interpretation Start (Fig-9).

This interpretation Start can be changed at any time throughout the Geosteering process, and simply acts as an initial spot to begin our Interpretation from. When we move on to Geosteering, you'll see that all of the data above the Interpretation Start will be hidden, as this starting point signals where we will begin correlating from and we don't need the data above it.

# **All Set!**

---

That's it, we've got our Typewell linked and referenced to the correct position relative to our Horizontal Well. In the next section we'll get into the process of Geosteering!