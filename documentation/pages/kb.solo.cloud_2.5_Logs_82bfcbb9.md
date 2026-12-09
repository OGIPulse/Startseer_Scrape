# ROGII | Help Resources

Source: https://kb.solo.cloud/2.5+Logs?updated_at=1766511954077

# **Logs Overview**

Logs can be loaded in to the project for both the lateral well and the typewell. Most log types are supported, with the most common including gamma, azimuthal gamma logs, ROP, Total Gas etc. [2.5 Discrete Logs](/2.5+Logs#DiscreteLogs) can also be created within StarSteer to display data such as lithology or oil shows.

A detailed description of importing logs can be found in [Section 3.3](/3.3+Typewell). A detailed description of exporting logs can be found in [Section 4.6](/4.6+Logs).

**Display options:** Logs are displayed in the horizontal track, the vertical track, and can be placed along the well trajectory in the geosteering cross-section.  
  
A quick reference to any of the topics relating to Logs can be found below.

---

# **The Log Format Tab**

The **Log Format** tab becomes active when a log is selected in the [Object Tree](/1.1+Object+Tree).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/log%20format%20tab.png?version=4&modificationDate=1734541842538&cacheVersion=1&api=v2&width=1519&height=149)

**Format**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2021-9-2_10-47-39.png?version=1&modificationDate=1630601260929&cacheVersion=1&api=v2&width=242&height=124)

**Line:** When selected changes the log display to a continuous line along with changing the color of the selected curve.  
**Point:** When selected changes the log display to individual points along with changing the color of the selected curve.  
**Scale:**Set the lower and upper limits of the log's scale.  
**Reset min/max:**Reset the log's scale to original settings.

**Discrete:** Allows users to convert the log into a "Discrete" log. Whereby users can assign lithologies to certain log values. For more information on Discrete Logs, please scroll down to the Discrete logs section of this page.

**Fill and Fill Options**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2020-9-8_11-40-57.png?version=1&modificationDate=1599586859109&cacheVersion=1&api=v2&width=395&height=102)

**This section controls the log's fill in tracks and along well trajectory in the cross section window.**

* **Solid Color:** Uses a solid color for fill according to the "Fill in" settings.
* **Palette:** Uses a set color gradient based on fill settings.
* **Min/Max:** Defines the upper and lower limit for log values.
* **Reset min/max:** Resets min/max values to default
* **Fill in Track:**  Toggles the log fill on/off in the horizontal and vertical tracks as well as along the wellbore.
* **Fill in:**Log fill settings: Track to log, log to track, log to log, log to cutoff, & cutoff to log.
* **Log:** Sets another log as a cutoff (only in log to log fill).
* **Cutoff:**  Establishes a fixed cutoff value (only in log to cutoff fill).

**X-Section/Map View Display**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/flip%20option.png?version=2&modificationDate=1734542231859&cacheVersion=1&api=v2&width=234&height=99)

**This section controls the log display along the well bore in a X-section and MapView.**

* **Width:** Controls the distance from the wellbore the log will project.
* **Above/Below:** Determines whether the log appears above or below the wellbore.
* **Left/Right:** Determines whether the log appears left or right the wellbore.
* **Log scale:** Plots the log on a logarithmic scale.
* **Flip Option:** Flips log in X-section or MapView.

**Data**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2020-9-8_11-46-1.png?version=1&modificationDate=1599587163437&cacheVersion=1&api=v2&width=88&height=100)

**Log spreadsheet:** Access the raw data associated with the log. See below for further details.

**Filter**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2020-9-8_11-46-27.png?version=1&modificationDate=1599587189264&cacheVersion=1&api=v2&width=186&height=102)

**These options are very useful for cleaning up dirty logs, particularly as they are being streamed in via WITSML.**  
**Despiking:** Visually decrease the amplitude of the log signature's spikes.   
**Averaging:** Smooths the curve to reduce the amount of noise on the log.  
**Inclination dependent filter:** Removes the filter in the vertical section and gradually increases the amount of filtering as the inclination increases. Most accurate method of filtering data

**MD Range**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2020-9-8_12-1-20.png?version=1&modificationDate=1599588082636&cacheVersion=1&api=v2&width=122&height=101)

**Min / Max:** When these values are entered, it will change the measured depth values for which the log is displayed. Ex Min value will be the minimum point at which the log is displayed, Max will be the uppermost MD limit where the log will be displayed.   
**Reset MD range:** Resets MD min/max values to default.

**Operations**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/Screenshot%202024-01-03%20135715.png?version=1&modificationDate=1704315294033&cacheVersion=1&api=v2&width=223&height=151)

**Gap Fill:**  Use to connect points along the log if short segments of data are missing.

---

# **Log Spreadsheet**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2020-9-8_12-3-29.png?version=1&modificationDate=1599588211021&cacheVersion=1&api=v2&width=187&height=249)

The Log spreadsheet contains all the data pertaining to the selected log.

* The MD and log values can be manually entered or altered.
* Rows can be deleted or created within the spreadsheet.
* Values can be copied and pasted into the columns.

To show logs with sparse data the user should select **Point** format in LOG FORMAT Tab.

# **Discrete Logs**

A video of this process can be viewed below.

To create a Discrete Log, Import the Log into the Well as normal. Enter the Log Format ribbon by selecting the log in the Object Tree and :

**Step 1**: Check the "Discrete" box

**Step 2**: Select Palette to assign a colour and name to each log value

For a log to be eligible for conversion to a Discrete Logs, there cannot be any decimal values and there must be 50 or less different values

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/Discrete.png?version=1&modificationDate=1599593878021&cacheVersion=1&api=v2&width=1246&height=131)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/2020-03-25_13-56-48.png?version=2&modificationDate=1585166321530&cacheVersion=1&api=v2&width=367&height=389)

Be sure to check out the video (right) for a quick overview on creating discrete logs and extending horizons.

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/Discrete log and Extend horizons.mp4)

---

# **Operations Tab**

The operations tab allows users to do a number of different tasks related to the object selected from the object tree. In this section, we'll take a deeper look at the Operations tab and how it relates to logs.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2022-8-2_12-59-2.png?version=1&modificationDate=1659466744109&cacheVersion=1&api=v2&width=702&height=132)

When a log is selected from the object tree and users click on the Operations Tab, they'll be presented with the option to create a **Confidence Log (Conf. Log)** or a [**Pseudo Typelog**](/6.1+Pseudo+Typewell).  
  
The confidence operation creates a correlation log of how well a selected interpretation matched against that of a selected Typelog. This is great for getting an idea of a correlation in real-time or for conducting look-backs where a user may not be 100% confident with a certain correlation.

**Confidence Log**  
  
The following will give a detailed description of the **Confidence log**, setting one up and creating a new log.  
  
**Typelog**: Here users can choose to correlate against any Typelog that they have loaded.  
  
**Interpretation**: Allows users to select the interpretation they wish to run the confidence log on.   
  
**Create**: Will create a new Confidence log based on the Typelog and interpretation selected.

The Output from creating a new confidence log will take the following format: Confidence\_log\_"selected log from object tree"\_" Typlelog"\_" Interpretation used"

Once a confidence Log has been created, a typical output might look like the image to the right.   
Note the newly created confidence log has all the same formatting and functionality as any other log within StarSteer.

**Pseudo Typelog**

A Pseudo Typelog is a vertical TVD log constructed based on the geosteering interpretation of a lateral well. It is typically used as a Typewell to steer other wells in the area if there are no vertical pilot holes or the existing pilot holes have poor correlation with laterals.

Now, pseudo typelogs can take thicknesses from your Active Segment, or from the original Typewell that was linked to your interpretation. For more, see [**Section 6.1 Pseudo Typewells**](/6.1+Pseudo+Typewell).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2022-8-2_13-4-54.png?version=1&modificationDate=1659467095662&cacheVersion=1&api=v2&width=949&height=137)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2020-9-11_15-13-17.png?version=1&modificationDate=1599858801203&cacheVersion=1&api=v2&width=600&height=290)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2022-8-2_13-0-51.png?version=1&modificationDate=1659466852569&cacheVersion=1&api=v2&width=714&height=134)

---

---

# **Displaying Logs in Map View**

In StarSteer version 2023.3 and up, a single log or multiple logs can be displayed in **Map View;**bring the log data in bulk or individually.

---

## **Display log(s) for multiples wells**

* Go to *Group Tree* > *Logs* folder > Toggle the log(s) to be displayed in the map or drag and drop the log(s) from the *Logs* folder in **Map View.**

* The log(s) will display in every well that has the selected log(s) loaded
* The Log(s) can now be filled with palette and color fills

***Note:*** The number above the log symbol shows the number of wells with that specific log. For example: 187 wells have GR logs, 28 ROP logs etc.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/Screenshot%202023-12-23%20181715.png?version=1&modificationDate=1704317580139&cacheVersion=1&api=v2&width=267&height=288)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image2024-4-16_13-17-28.png?version=1&modificationDate=1713295050676&cacheVersion=1&api=v2&width=586&height=298)

---

## **Display log(s) for individual well or few wells**

* Go to *Object Tree* > Wells folder > Select the well >  Interpretation > Select the log(s) or drag and drop the log(s) in **Map View.**

***Note:***Users can also select the well from Map View > mouse left click on top of the wellbore > the well will highlight on the Object Tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/Untitled6.png?version=1&modificationDate=1703706070095&cacheVersion=1&api=v2&width=336&height=445)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/Untitled7.png?version=1&modificationDate=1703706358527&cacheVersion=1&api=v2&width=450&height=269)

---

## **Logs displayed as Points in TVT**

 In StarSteer version 2024.1, Logs displayed as Points in TVT now reflect only actual data, without generating points at the interpretation segment boundaries.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/LogsTVT.png?version=1&modificationDate=1714665360646&cacheVersion=1&api=v2&width=334&height=249)

# **Export**

One of the unique features of logs in StarSteer is the ability to export single or bulk log files to an las file.

**Individual Export**:

In order to individually export logs, simply right-click on the log, select Export, and choose a file name and destination to save to.

![Export Logs.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/Export%20Logs.png?version=2&modificationDate=1758306237160&cacheVersion=1&api=v2&width=250&height=359)

**Bulk Export**:

The same process as exporting individual logs, except users can either individually select logs using the Ctrl key, or bulk select their logs using the shift key.   
Both selection methods will allow users to export their selected logs into a single las file.

**Tip**

Well Name and API from the StarSteer well header will be included inside the .LAS file after export

![Bulk Export Logs.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/Bulk%20Export%20Logs.png?version=2&modificationDate=1758306318224&cacheVersion=1&api=v2&width=249&height=377)

# Auto-calculated Logs

Dynamic, formula-based log generation in the “Calculator” tab. Output curves automatically update whenever input data changes.

**Tip**

Review the [Calculator Library](https://kb.solo.cloud/11.+Calculator+Library) to find a list of pre-made petrophysical formulas

1. Right click Parent Well>New>Calc Log

![Step 1 Calc Logs.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/Step%201%20Calc%20Logs.png?version=1&modificationDate=1765912297054&cacheVersion=1&api=v2&width=254&height=196)

2. Select Log in Object Tree, then Navigate to the “Calculator” Tab
3. Drag and Drop Log into the empty field
4. Select your function (Click “fx”) and enter the function. Logs can be calculated using wells or well lists

* “fx” options in dropdown: Math, Log to Log, Trigonometry, Trajectory

5. Select the Well to create the log in. The created Log will show up in the object tree, under this well.
6. Click “Update” to Run

![Step 2-6 Calc Logs.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/Step%202-6%20Calc%20Logs.png?version=1&modificationDate=1765912617850&cacheVersion=1&api=v2&width=441&height=174)

Starsteer 2027:

* Calculated logs now can be created by using existing well attributes in the project
* New Trajectory logs:

  + Up/Down distance to Plan: return a up or down distance from actual trajectory to the well plan
  + Left/Right distance to Plan: return a left or right distance to the well plan from the actual trajectory

![image-20260926-221821.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image-20260926-221821.png?version=1&modificationDate=1790461103955&cacheVersion=1&api=v2&width=509&height=342)![image-20260927-164859.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413466803/image-20260927-164859.png?version=1&modificationDate=1790527741076&cacheVersion=1&api=v2&width=330&height=322)