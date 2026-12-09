# ROGII | Help Resources

Source: https://kb.solo.cloud/2.+Completions+Data+Integration

[StarSteer /](/StarSteer) [Best Geosteering Practices /](/Best+Geosteering+Practices) [Post-Drill Articles](/Post-Drill+Articles)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

2. Completions Data Integration

---

# Introduction

---

One of the great advantages of StarSteer is being able to incorporate multiple types of data across disciplines into a single platform. This can be particularly useful for visualizing completions data because it allows you to see all of your relevant completions data, such as stage depths, pressures, volumes or other end of job data, relative to your interpreted position within the reservoir.

We’ll go through two different methods for importing Completions Data. The first method brings in the stage depths as a [Topset](/4.7+Topsets), allowing us to visualize the position of each stage in either our [Cross-Section Window](/1.2+Windows#Geosteering Window), the [Map View](/1.2+Windows#Map View) or even the [3D-View](/1.2+Windows#3D View). The second method brings data in as a Log, so it can only be viewed in the Cross-Section Window, however it allows us to also bring in our Completions Parameters for each Stage.

---

# Method 1 - Importing as a Topset

---

# Method 2 - Importing as a Blocked Log

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1407615009/image2019-6-4_16-1-19.png?version=1&modificationDate=1559685691762&cacheVersion=1&api=v2&width=460&height=250)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1407615009/image2019-6-4_16-1-45.png?version=1&modificationDate=1559685722323&cacheVersion=1&api=v2&width=460&height=250)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1407615009/image2019-6-4_16-3-5.png?version=1&modificationDate=1559685832440&cacheVersion=1&api=v2&width=460&height=250)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1407615009/image2019-6-4_16-4-11.png?version=1&modificationDate=1559685859242&cacheVersion=1&api=v2&width=404&height=250)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1407615009/image2019-6-4_16-4-32.png?version=1&modificationDate=1559685920345&cacheVersion=1&api=v2&width=460&height=250)

**Method 2 – Importing as a Log:**

This method for visualizing Completions is slightly more involved, but also allows us to bring in more data to characterize each Stage, and really takes advantage of StarSteer’s capabilities for data integration. For this method, we’ll be using an Excel Template to configure the data into a format that StarSteer can easily import prior to bringing it in. You can find the Template using the link below:

COMPLETIONS DESIGN TEMPLATE

[Completion\_design\_StarSteer\_Value.xlsx](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1407615009/Completion_design_StarSteer_Value.xlsx?version=2&modificationDate=1566855091500&cacheVersion=1&api=v2)

Please note, this method and template is optimized for Plug and Perf Completions which consist of a Stage bounded by Bridge Plugs (the depths we’ll be importing), however, once you are familiar with how this method works, you should be able to modify your data for either Open-Hole or Pinpoint Completions systems to bring those in as well. Please contact [support@rogii.com](mailto:support@rogii.com) if you require any assistance with this.

******Step 1****:** To get this process started, let’s first open up the Completions Template (linked above) and take a look at the fields we’ll be Importing. We’ll be bringing in data into the first 4 columns of this template, labeled A-D:

****A******:** This column holds the Stage Number or Name. This isn’t necessary to fill out, but if you do fill it out the Template will automatically create columns with the Stage Number and Midpoint that can imported using the steps detailed in Method 1 (above)

****B******:** This column holds the MD Value that represents one end of a Plug and Perf Stage. The way the template is set up, this column will hold the **Lower MD Value** that defines that particular stage (i.e. the plug depth that is closer to the Heel)

****C******:** This column holds the MD Value that represents the other end of a Plug and Perf Stage. The way the template is set up, this column will hold the **Higher MD Value** that defines that particular stage (i.e. the plug depth that is closer to the Toe)

****D******:** This column can be populated with any value that is relevant to each particular Stage (Fluid Volumes, Proppant Tonnages, observed Pressures, etc.). This column is not necessary, and if left blank the output column will simply contain a value of 0 or 1 (i.e. “On” or “Off”) which can be used to visualize Stage Depths on their own.

**\*\*\*Please also note\*\*\*** This template is designed to work with the format that most Completions Providers supply their end of job data, but may require some additional data manipulation. Namely, you should ensure that the Stage Data is listed in the order that it was actually comp­leted – so the Toe Stage Data (usually Stage 1) should be listed at the Top of the Template, with the Heel Stage data at the bottom.

******Step 2****:** Copy and Paste your Completions Stage Depth data into Columns B and C as shown. At this time, you can also fill in the Stage Number in Column A. If you do, you’ll notice that the Template will automatically create “Stage Labels” with corresponding Midpoint Depths in columns “S” and “T”. This data can be imported using the steps outlined in Method 1 above.

******Step 3****:** If you have data you would like to display on a per Stage basis, fill in that data in Column D. I’ve chosen to put in my observed Breakdown Pressures for each Stage in this column.

******Step 4**** (not shown):** Once you’ve input all the relevant data into this Template, be sure to go up to “File”, select “Save As” and save your completed Template somewhere that you can easily find it for Importing into StarSteer!

******Step 5****:** Now that your data is ready for import, go ahead and right click on your well of interest in StarSteer, and select Import à Log. You can then use Windows Explorer to navigate to the file you saved in Step 4, and Select “Open”.

******Step 6****:** Upon opening the file, you’ll be met with the “Import well log” window. On this window, you’ll want to use the scroll bar at the bottom to scroll over to the right until you find the Column labeled “Output”. Then you’ll want to click on the Row which represents the first row of data to be imported – this should be “Row 2”.

******Step 7****:** Once you’ve selected Row 2, the dropdown boxes should align just above this row. From here, you can use the dropdown boxes to assign the values under “Output” to MD. Then you can click in the dropdown box immediately to the right, and type in the name of the value you’re importing – in this case, we’re importing Breakdown Pressures, so we’ve typed this in the dropdown.

******Step 8****:** Lastly, go ahead and click “OK” to import your data, you should see a new Log appear in your Object Tree with the name you assigned in Step 7. The last screenshot shows what your display should look like when you plot this new “Blocked Log” on the Horizontal Track in your cross-section window.

If the tops names projected on the horizontal track representing stages are unwanted. Select the topset with the stage name and turn off the Horizontal option. This will hide the names in the horizontal track only.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1407615009/image2019-7-19_11-30-57.png?version=1&modificationDate=1563553857078&cacheVersion=1&api=v2&width=341&height=120)

# All Done!

That’s it! You’ve now learned two fast and easy ways to import your Completions Data into StarSteer so that you can visualize it alongside your structural Interpretation. Be sure to check out the other best practices articles for even more powerful workflows you can use to level-up your StarSteer knowledge!

If you have any other questions or need any help, please don't hesitate to contact us at [support@rogii.com](mailto:support@rogii.com) !