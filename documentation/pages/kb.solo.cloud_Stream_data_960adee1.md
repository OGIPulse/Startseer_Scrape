# ROGII | Help Resources

Source: https://kb.solo.cloud/Stream+data?updated_at=1767134086558

[Solo Feed /](/Solo+Feed) [Well Streaming](/Well+Streaming)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Stream data

In this section explains what each one does and its options. For the basic steps, see How to Start Streaming.

A data type appears as a target only when your source carries that kind of data.

---

# 1. Trajectory

Streams surveys from a WITSML server, a cloud platform or a survey server (for example SuperiorQC or MagVAR) into the well's trajectory. Drag the trajectory onto **Trajectory** and choose Merge, Append or Replace

[WITSML](/WITSML+Link+Configuration), [Cloud Platform](/Cloud+Platforms) or [Survey Server](/Survey+Servers) Setup needs to be completed prior to Trajectory Streaming.

You can add WITSML connections to many wells and stream data simultaneously.

Once dropped, the trajectory data would stream directly into Solo project, and should be accessible from Starsteer once you connect to the project.

![image-20261126-185413.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/image-20261126-185413.png?version=1&modificationDate=1795719255568&cacheVersion=1&api=v2&width=1096&height=305)

Figure: Drag the trajectory from Source Data tab on the right to the trajectory section on the left to start trajectory streaming.

---

# 2. Logs

Streams depth-based curves into Solo logs, which StarSteer reads.

* Drag a curve, several curves (hold **Ctrl**) or a whole log folder onto **Logs**. You can also tick a curve's checkbox, or click a curve and choose an option from its menu.
* Logs take only depth-indexed curves. Time-indexed curves go to **Traces**.
* **Folders:** choose a Solo folder to stream into, or create one. You can nest folders.
* **Search and filter:** search by name, or filter the source curves by unit.
* **Templates:** apply a saved template to select and rename curves automatically. See Templates.
* **Rename, offset, pause:** rename a curve as it streams, shift it with a depth offset, or pause streaming with the stop control.
* **Add curves any time:** new curves join a running stream without restarting the others.

Each curve's **Updated** time shows when data last arrived

![image-20261126-192901.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/image-20261126-192901.png?version=1&modificationDate=1795721344277&cacheVersion=1&api=v2&width=520&height=274)

---

# 3. Traces (Time and Depth)

Traces feed DrillSpot charts and the Driller's Panel. Switch between **Time** and **Depth** to see each set.

* **Automapping** maps recognized mnemonics to library traces in one click. Typical traces are Hole Depth, Standpipe Pressure, Gas, Survey MD, Inclination, Azimuth, Gamma Ray and Temperature.
* **Drag and drop** a curve onto a library trace, or onto **Custom Traces** to create a new one. Drop a whole folder to automap all its curves.
* **Hints** show a green check when a trace has data and a blue circle when data is missing. Empty traces have their own icon.
* **Unit errors:** click the error box (Time or Depth), then choose the correct unit in **Set Unit**. The error clears.
* **Restart** a trace stream in full, for new data only, or from a time or depth you choose. Data you already have is not downloaded again.

![image-20261126-194204.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/image-20261126-194204.png?version=1&modificationDate=1795722126584&cacheVersion=1&api=v2&width=520&height=272)![image-20261126-194709.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/image-20261126-194709.png?version=1&modificationDate=1795722431846&cacheVersion=1&api=v2&width=520&height=133)

---

# 4. DDR Streaming

DDR (Daily Drilling Report) data can be streamed into the Solo environment by utilizing [Feed - email parsing](/Email+Parsing).

After parsing these daily reports into Solo they can be visualized inside of StarSteer as comments or at the bottom of the [Well Card](/Landing+Page#Well-Cards) in the [Boss Dashboard](/Landing+Page#Boss-Dashboard).

![image-20250625-204921.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/image-20250625-204921.png?version=1&modificationDate=1762681167747&cacheVersion=1&api=v2&width=356&height=518)

![image-20250625-213943.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/image-20250625-213943.png?version=1&modificationDate=1762681167778&cacheVersion=1&api=v2&width=760&height=363)

### Email Parsing from PDF

### PASON DDR Connection

DDR Data can be streamed with a PASON connection.

1. Select your Project, then your well in the object tree
2. Click Add Source
3. Select Pason

![Add Pason Source.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/Add%20Pason%20Source.png?version=1&modificationDate=1762681167798&cacheVersion=1&api=v2&width=356&height=203)

4. Click +Add New

![Add New Pason Connection cropped.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/Add%20New%20Pason%20Connection%20cropped.png?version=1&modificationDate=1762681167817&cacheVersion=1&api=v2&width=168&height=136)

5. Enter Connection Name, username, and password, then click Connect

![Add Pason Connection Login Details cropped.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/Add%20Pason%20Connection%20Login%20Details%20cropped.png?version=1&modificationDate=1762681167836&cacheVersion=1&api=v2&width=356&height=338)

6. Select your well in the dropdowns to connect to. Click Select and Save

![Select and Save cropped.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/Select%20and%20Save%20cropped.png?version=1&modificationDate=1762681167854&cacheVersion=1&api=v2&width=356&height=338)

7. The connection will show in the list of sources. The DDR icon indicates a DDR connection

![DDR Icon.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/DDR%20Icon.png?version=1&modificationDate=1762681167874&cacheVersion=1&api=v2&width=285&height=141)

8. Allow some time for the data to stream and summarize. It will show in the Boss Dashboard at solo.cloud

![BOSS Dashboard Pason DDR.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5421727799/BOSS%20Dashboard%20Pason%20DDR.png?version=1&modificationDate=1762681167893&cacheVersion=1&api=v2&width=356&height=315)

# **5. Mudlogs**

Streams WITSML mudlog objects in real time. They appear in StarSteer's Logs tab and in DrillSpot.

# **6. Image log**

Builds an image log from WITSML curves and streams it to StarSteer, updating as new data arrives.

# **7. Mud reports**

Mud reports sent to an Email source are parsed into DrillSpot data and into StarSteer depth logs with weight parameters.

# **8. Rig Memos**

Depth-based WITSML messages stream into a **Rig Memos** folder. StarSteer and DrillSpot use the same folder name.

# **9. Sections & Runs**

Streams sections, runs and components (from Innova and NOV) for DrillSpot. Choose **Append** to add to existing data, or **Replace** to overwrite it.

# **10. Slide sheets**

Streams slide sheet data for DrillSpot. You can also map continuous inclination and azimuth from MWD and rotary steerable tools as optional depth inputs.