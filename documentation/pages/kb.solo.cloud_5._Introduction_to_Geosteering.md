# ROGII | Help Resources

Source: https://kb.solo.cloud/5.+Introduction+to+Geosteering

# **Introduction**

---

In this section, we'll begin the process of Geosteering our Horizontal Well that we've been working with for the previous few sections. We'll go through the various features that are most commonly used during the Geosteering process, and how to implement them. As well, we'll discuss some best practices, and tips and tricks to help you in your Geosteering endeavors. As has been the norm for the past few sections, the **Blue**portions will focus on processes and procedures while the **Red** portions will take a broader look at the theory behind StarSteer and Geosteering.

It is worth noting that the well we've been using as an example is actually a fairly complex well, and may be quite difficult to Geosteer all the way through if this is your first time. The benefit of using this more complex well is that it more clearly demonstrates the various geosteering features within StarSteer by nature of it's more complex structural interpretation (e.g. incorporating faults, drastic changes in bedding dip, etc.). However, you shouldn't feel discouraged if you find this example to be difficult to geosteer as indeed it is quite difficult! Towards the end of this section you will find a couple more example data sets which would be great places to start if you're looking for some more geosteering practice.

# **Before we Begin**

---

Before we dive into Geosteering, let's make sure that we have all the data we need to get started:

First, we'll need to ensure that all the proper data is loaded - namely, we need a Horizontal Well with MWD Logs, as well as a Typewell with corresponding Logs (Fig-1). We'll also want to make sure that we've gone through the Typewell Referencing process so that our Horizontal Well and Typewell are linked, and the data has been shifted to align in vertical space. (Fig-2)

For help completing these first 2 steps, please see the previous sections.

![image-20250929-113952.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019117608/image-20250929-113952.png?version=1&modificationDate=1759145994742&cacheVersion=1&api=v2&width=400&height=261)![image-20251002-065016.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019117608/image-20251002-065016.png?version=1&modificationDate=1759387819434&cacheVersion=1&api=v2&width=596&height=311)

# **Creating Horizons**

---

# **The Concept of Strat-Based Geosteering**

---

# **The Geosteering Cross-Section Window Explained**

---

**Creating Segments and Stretching/Squeezing the Gamma Log**

---

# **Introducing Fault Blocks**

---

![image-20251005-094012.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019117608/image-20251005-094012.png?version=1&modificationDate=1759657224829&cacheVersion=1&api=v2&width=596&height=312)![image-20251005-094100.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019117608/image-20251005-094100.png?version=1&modificationDate=1759657273784&cacheVersion=1&api=v2&width=556&height=290)![image-20251005-094509.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019117608/image-20251005-094509.png?version=1&modificationDate=1759657522626&cacheVersion=1&api=v2&width=596&height=311)![image-20251005-094605.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019117608/image-20251005-094605.png?version=1&modificationDate=1759657590251&cacheVersion=1&api=v2&width=596&height=312)

Sometimes in more complicated reservoirs, simply stretching and squeezing the Log response isn't enough to get a good match to the Typewell. If we're unable to get a match using the techniques above, we can often do so by creating fault blocks to move the gamma response up or down to a different portion of the Typewell. Let's a look at an example in our current well which comes up immediately after where we left off above:

**Step 1**: Click on the "New segment" button under the "Mode" Tab.

**Step 2**: Drop a new segment boundary around 12,500' MD.

**Step 3**: Zoom into the vertical track and use the Green line to try and stretch/squeeze the Gamma response into place. You'll find that no matter how much stretching and squeezing you do, even if you find a decent match, it's hard to find a very convincing one.

**Step 4**: Bring the Green line of the latest segment down until the interpreted dip is around 92.5 deg. This obviously doesn't match the gamma of our Typelog, however, it's roughly in line with the dips we've been interpreting, and looks like it could fit our Typelog if we were to shift it upwards a few feet.

**Step 5**: To shift that segment up, simply left-click in the vertical track within the segment boundaries (somewhere between the Green and Blue lines as opposed to on them) and shift the whole segment upwards until it matches. You'll notice a few changes as we do this. First, the whole block shifts down in our cross-section window, and 2 new labels show up on each segment boundary. These numbers represent the throw of the 2 faults we just introduced. Second, you'll see that the dots on the segment boundaries have changed from being closed circles to open circles (**A** and **B**). Open circles represent faulted segment boundaries, while closed circles represent dip changes.

**Step 6**: We got our gamma response to match up nicely, but by shifting the whole block we created 2 fault boundaries, when we probably only need one in reality (the one at the beginning of the segment). To change the segment boundary at the end of our active segment back to a dip change Right-click on the segment boundary (Green line) either in the cross-section or in the vertical track. A context menu will appear allowing us to toggle between either a Fault or a Dip change. Alternatively, since there are only 2 types of segment boundaries, we can double-click on it to toggle between the 2.

Creating faults in StarSteer is easy to do and can greatly enhance your ability to get a good correlation between your Lateral and your Typewell. As a quick word of caution going forward though, generally it isn't advised to introduce faults into your interpretation unless you are expecting to encounter some faulting within your reservoir, or you have other data sets to corroborate it. (seismic evidence, offset faulting, etc.)

# **Some Useful Tips to Take Away**

---

# **Happy Geosteering!**

---

Thanks for joining me for this Intro into the world of Geosteering in StarSteer! You're well on your way to being able to confidently geosteer any well in any formation. As I mentioned above, the data we used in this example belongs to a fairly complex well, so don't be discouraged if you find it difficult at first! As a starting point, please see the dataset below which belongs to a different well that is much more friendly for first-time geosteerers:

[DATA.zip](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019117608/DATA.zip?version=1&modificationDate=1552800577092&cacheVersion=1&api=v2)

The methods and workflows we went through for loading data, setting up a project, Typewell referencing and geosteering are all valid for this well also, and it will be great practice to go through those steps again without having step by step instructions tailored to the dataset.

Please don't hesitate to contact us if you have any questions or concerns, and happy geosteering!