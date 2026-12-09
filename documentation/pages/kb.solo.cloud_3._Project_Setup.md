# ROGII | Help Resources

Source: https://kb.solo.cloud/3.+Project+Setup

# **Introduction**

---

For this section, we'll be going through an example of how to set up a basic Geosteering project with one Horizontal well, and one Typewell. This section will alternate between portions that outline step by step instructions on the process of importing data, and portions where we'll take a broader look at what we're doing and explain concepts, as well as discuss best practices. While we would highly recommend reading through the whole section to gain a better understanding of how StarSteer stores data and functions overall, you can simply go through the portions in Blue which contain the step-by-step instructions. The portions in Red will be more focused on explaining the details of how data exists in StarSteer and bring to attention some best practices, and things that could potentially cause problems. Having a good understanding of the Red sections of this page will make moving forward in StarSteer much easier and will likely prevent a lot of the confusion first-time users sometimes have.

To follow along with the example project outlined in this section please make sure you have the sample dataset shown below (Fig-1):

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/3PS1.png?version=1&modificationDate=1559667128314&cacheVersion=1&api=v2&width=715&height=249)

These files can be downloaded from the following link: [Well and Typewell.zip](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/Well%20and%20Typewell.zip?version=3&modificationDate=1559667188813&cacheVersion=1&api=v2)

The folder contains the Directional Surveys for both the Horizontal Well and the Typewell in .XLS format. Directional Surveys can also be imported from .TXT, or .CSV format. Next we have the Logs in .LAS format for both the Horizontal and the Typewell. For Logs, .LAS format is preferred as StarSteer has a smart importer for LAS 2.0 formatted files, however, Logs can also be manually imported from .XLS or .TXT format files.  Lastly, we have a file containing MD Tops for the Typewell in .XLS format, which we'll use to create Horizons for our Geosteering Interpretation. Much like the other types of data we have, Tops can also be brought in from .TXT format files.

If you wish to go through this example with your own data, feel free as the workflow will be the same regardless of data set.

# **Directional Surveys**

---

Before we get started in StarSteer, let's take a quick look at the directional survey, and discuss the relevant data fields we'll be importing (Fig-2):

# **The Drag & Drop Method**

---

Now that we have a better understanding of what data we'll be bringing in, let's go back into StarSteer and begin the process of importing data. The easiest way to import well trajectories into StarSteer is to simply drag and drop the survey file directly into the program. Once we do this, an “Import Trajectory” window will pop up, confirming that StarSteer recognizes the file as a well trajectory. Any time we drag and drop an Excel file or a Text file, StarSteer will assume it is a Well Trajectory and try to import it as such, so if we have Logs or Topsets in either of these formats we can't use the Drag & Drop Method - we'll get into how to import these data sets later.

# **The Import Trajectory Window**

---

# **Importing Well Trajectories**

---

# **Navigating the Cross-Section Window and Well Trajectory Spreadsheet**

---

Now that we've gotten our well loaded in (Fig-6), we can use the scroll wheel within the Cross-Section window to zoom our view in and out, and we can pan around the screen by clicking in the scroll wheel and moving the mouse around. There are 2 tracks for displaying data in the cross section window, a horizontal track along the top, and a vertical track on the right-hand side. We can re-size these tracks by hovering on the track edges and dragging them to the desired size. On the left-hand side, we have the Object Tree. All of the data we import into StarSteer will appear within the Object Tree in one of the 4 categories listed.

If we hover our mouse over the wellbore in the cross-section window, the **Status Bar** along the bottom of the screen displays all the relevant data related to the well's position in space, and updates dynamically as we move the mouse along the wellbore.

Up at the top of the screen we have a number of Tabs that give us access to various Tools, Modes, and ways to connect to external Databases such as our Rig EDR.

If we select our Well in the Object Tree, we see a new Tab show up to the right of our existing ones. The rightmost Tab is always a **Format Tab**, and pertains to whatever Object is highlighted within the Object Tree. Here we can change the way our well appears in StarSteer by choosing a line color, weight or style.

If we right click on our well in the Object Tree, we get a **Context Menu**that gives us access to a number of options for that well, such as importing additional data, exporting our well data or renaming our well. The last option in the Context Menu for any object in the Object Tree is always a **Spreadsheet**. The **Spreadsheet** for any object houses all of the data relevant to that object, let's open up the spreadsheet for our well and take a look at it (Fig-7). We can see here the data which we imported from our Directional Survey, including the Surface Location data along the top, and the MD, Inclination and Azimuth columns. Along the rest of the spreadsheet, we can see that StarSteer has calculated the remainder of the relevant data automatically. The spreadsheets in StarSteer function similarly to how you might expect them to from a program like Excel. We can highlight cells and insert or delete rows using the left and right mouse buttons respectively. Additionally, we can double click on any of the cells we imported and manually change the values.

![image-20250928-080556.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/image-20250928-080556.png?version=1&modificationDate=1759046760262&cacheVersion=1&api=v2&width=876&height=576)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/image2023-1-19_13-27-4.png?version=1&modificationDate=1674160026244&cacheVersion=1&api=v2&width=1217&height=552)

# **Importing Log Data**

---

![image-20250929-070640.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/image-20250929-070640.png?version=1&modificationDate=1759129602585&cacheVersion=1&api=v2&width=683&height=358)![image-20250929-070857.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/image-20250929-070857.png?version=1&modificationDate=1759129740530&cacheVersion=1&api=v2&width=683&height=365)

Now that we’ve set up our well trajectory to display how we want it, let’s go ahead and import some log data for our lateral. When importing logs from an LAS file, we’re able to use the same drag and drop method as we did for the well trajectory. Let’s grab our LAS file and drag it into StarSteer (Fig-8). This will prompt an LAS Import Window to pop-up (Fig-9).

**Step 1:** Drag and drop the LAS File directly onto the Well in the Object Tree - doing this will tell StarSteer that this is the destination well we wish to import the data into.

**Step 2:** Select the logs you would like to import by checking their respective boxes. In this case we'll bring in only Gamma Ray (GR), Rate of penetration (ROP) and Temperature (TEMP).

**Step 3:**Select "OK" to Import the selected Logs.

# **Displaying Logs in the Cross-Section Window**

---

# **Importing Typewell Data**

---

# **Importing Topset Data**

---

The last piece of data we’ll need to import before we can start the Typewell Referencing and Geosteering process is tops for our typewell. As these are usually stored in a Text or Excel File, we can't simply drag and drop this data into the typewell as StarSteer would attempt to import the data as a Well Trajectory. Instead, we'll go through the "manual method" of importing data for our Topset.

**Step 1:** right-click on the well that already contains tops and select Import > Topset (Fig-16A). In the Explorer Window, navigate to the location of your file and click Open to load the topset . **Alternatively**, you can create a new topset manually by right-clicking on the Typewell, selecting New > Topset (Fig-16B), and then drag and drop your tops into the newly created topset.

**Step 2:** Much like the Import Trajectory Window, the Import Topset Window has a movable row of drop-down boxes. Left-click on Row 2 to indicate that this is the row where we want to start importing data from. Then, using the drop-down boxes, line up the first Column with "Top Name" and the second Column with "MD" (Fig-17).

**Step 3:**Click "OK".

The Topset now appears nested in the Object Tree beneath our Typewell. If we toggle it on, it will be displayed on the Typewell in the Cross-section window, as well as on the Vertical Track (Fig-18). We can also expand our Topset and toggle on/off specific Tops individually.

![image-20250929-072842.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/image-20250929-072842.png?version=1&modificationDate=1759130925213&cacheVersion=1&api=v2&width=683&height=358)

![image-20250929-072107.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/image-20250929-072107.png?version=1&modificationDate=1759130469546&cacheVersion=1&api=v2&width=683&height=356)![image-20250929-072114.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/image-20250929-072114.png?version=1&modificationDate=1759130477230&cacheVersion=1&api=v2&width=643&height=336)![image-20250929-072315.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/image-20250929-072315.png?version=1&modificationDate=1759130598065&cacheVersion=1&api=v2&width=683&height=416)

# **Topset Spreadsheet and Editing/Picking Tops in StarSteer**

---

![image-20250929-073116.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/image-20250929-073116.png?version=1&modificationDate=1759131079555&cacheVersion=1&api=v2&width=683&height=381)

![image-20250929-073247.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/270172241/image-20250929-073247.png?version=1&modificationDate=1759131170145&cacheVersion=1&api=v2&width=683&height=357)

Now that we've gotten our Topset data loaded in and we can display it, let's take a look at our Topset Spreadsheet and some of the added functionality it affords us now that the data has been loaded into StarSteer. To open the Topset Spreadsheet, right-click on the Topset in the Object Tree and select "Spreadsheet" which is the last option in the Context Menu.

Taking a look at the Spreadsheet (Fig. 19), we can see that StarSteer has automatically calculated a wealth of relevant positional data for each Top. The first 2 Columns are the data we imported, while the remaining Columns are calculated automatically based on the MD Values we entered, and the Directional Survey and Surface Location information we entered for our Typewell. Additionally, just like the other Spreadsheets in StarSteer, this functions much like an Excel sheet. We can right-click to Insert or Delete cells, we can also Copy any of the information in here and Paste it directly to Excel or vice versa. If we want to update any of our Topset data, we simply double-click on the relevant cell for the Top we want to update (either the Top Name or the MD) and manually enter a new Name or Value.

We may also find once we have our Topset data imported that we want to change the value of our Tops, or add new ones to delineate our Target Zone. We can do this by manually entering an MD Value in the spreadsheet as described above, but we can also edit Top locations visually on the Vertical Track. (Fig. 20)

**A:** If we highlight the Top we want to edit in the Object Tree, we can see the option to "Edit Top" in the Top Format Tab. This setting is a toggle, so if we toggle it on, we go into "Edit mode" for that Top.

**B:** When we're in "Edit mode" we can hover within the Vertical Track and pick a new position for our Top based on the Gamma Ray signature. The dashed line indicates the current position of the Top while the solid line shows where the new position will be once we click to move it.

# **All Set!**

---

That's it! We've got all the relevant data we need for both our Horizontal Well and our Typewell loaded into StarSteer. In the next section we'll pick up where we left off and go through the Typewell Referencing process using this same dataset.