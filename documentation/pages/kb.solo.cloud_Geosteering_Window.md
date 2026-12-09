# ROGII | Help Resources

Source: https://kb.solo.cloud/Geosteering+Window

**Navigating StarLite Web**

This page provides a detailed description of the Geosteering window, along with an overview of every tool available in StarLite.

# I. Geosteering Window

The main viewer window behaves very similar to StarSteer. On the left, we see the Object Tree containing all the objects that are stored within the well in the StarSteer project. Each individual user can customize which objects they would like to view in the cross-section or on the tracks. The number of tracks is customizable.

![SL Navigation 2-20-25.jpg](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/SL%20Navigation%202-20-25.jpg?version=1&modificationDate=1740077911935&cacheVersion=1&api=v2&width=1000&height=474)

**A: Object tree** - Allows users to manipulate data on/off in the object tree, switch between interpretations, select multiple interpretations by tapping on the name, make interpretations active with double-click, show/hide horizons under interpretations. Grids are not available in StarLite. (Must be in Custom Mode to adjust)

**B: Search** - Type in the name of an object to narrow down objects within the Object Tree.

**C: Change project or well** - Click on the Project name to select a different project or select the lateral drop down menu to change the well displayed within the project.

**D: Track Settings**- Hover over any horizonal or vertical track to make the 'Track Settings' icons appear. "Add Track" or "Remove Track" or change the track between Linear Scale (LIN) or Logarithmic Scale (LOG). Tracks can be added after or between other tracks.

**E: Show Zone Statistics**- Select this icon to bring up a Zone Statistics window. Edit the horizons and MD range for zone statistics calculations. (See Zone Statistics for more information)

**F: StarLite icons**- See section below on StarLite Modes for more information on each icon.

---

# II. Widgets

## **1. Zone Statistics**

You can toggle on **Zone Statistics** in StarLite Web Viewer to quickly check on your well's position. The Zone Statistics header is a great way to get quick information on the target line, well position relative to horizons, latest survey points, and In-Zone % data.

To toggle on and use the Zone Statistics function, follow the steps below:

**Step 1:** Click the icon at the top-right corner of the cross-section window to reveal the **'Show zone statistics'** function.

**Statistics Widget**

Tap on the widget to flip between different statistics.

* % in Zone
* Enter/Exit Zone in X Distance Calculation
* Distance to Nearest Horizons from Last Survey Position
* Vertical and Left-Right Distance to the Target Line
* Vertical and Left-Right Distance to the Well Plan
* Display survey information from one of the last 3 surveys

Long tap on the widget to edit horizons and MD range for zone statistic calculations.

Change settings in custom mode and “Save as default “ for easier access.

**Step 2:**From the dropdown menus in the zone stats header, choose your current target line and horizons of interest. Manual enter values for custom MD range.

|  |
| --- |
| * All zone stats calculations are based on the range of horizons set from the dropdowns, beginning at the 'Interpretation Start' point, which can be set in [Typewell Referencing](http://starsteer.atlassian.net/wiki/spaces/SS/pages/997490689/5.1+Typewell+Referencing) mode in StarSteer. * Starred top and bottom horizons from StarSteer are automatically selected in Zone Stats. The MD Range start depth is auto-set where the trajectory intersects the starred top horizon. |

**A: Target Line:** Choose which target line you want to see statistics for

**B: Well Plan:** Choose which Well Plan you want to see statistics for

**C: Target Top and Bottom Horizons:** These horizons will be set from the starred top and bottom horizon in the StarSteer project. They can be changed here in the zone statistics settings.

**D: MD Range:**The start and end of the zone statistics MD range can be set here.

1.

![image-20251111-105653.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20251111-105653.png?version=1&modificationDate=1762858619466&cacheVersion=1&api=v2&width=619&height=294)

2.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/Snag_1a77e70a.png%3Fversion=1%26modificationDate=1710356327688%26cacheVersion=1%26api=v2?version=1&modificationDate=1762848987577&cacheVersion=1&api=v2&width=164&height=149)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/Snag_1a7c5fa2.png%3Fversion=1%26modificationDate=1710356620271%26cacheVersion=1%26api=v2?version=1&modificationDate=1762848987597&cacheVersion=1&api=v2&width=1328&height=441)

---

## **2. Time Vs Depth**

You can toggle Time Vs Depth in StarLite Web Viewer and keep the geologist informed about rig activities. The rig activities could be set in Solo Feed and automatically display in the Time Vs Depth widget.

Once streaming is configured in Solo Feed with golden traces mapped, the widget displays current **Bit & Hole depth** along with Rig Activity status and brief information about the recent past.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/Screenshot%25202024-02-04%2520084230.png%3Fversion=1%26modificationDate=1707687651146%26cacheVersion=1%26api=v2%26width=865?version=1&modificationDate=1762848987617&cacheVersion=1&api=v2&width=800&height=396)

#### **\* Widgets Status**

The widget is clickable through four states to show data for the past 1 hour, 6 hours, 12 hours, and 24 hours.

---

#### **\*Drilling Statistics**

The dot indicate Drilling Statistics and shows if the well is streaming and how long ago.

* A green dot indicates that the well is streaming.
* A yellow dot indicates that the well was streaming.
* Red dot indicates the well stopped streaming.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/Screenshot%25202024-02-04%2520073502.png%3Fversion=2%26modificationDate=1707687956686%26cacheVersion=1%26api=v2%26width=190?version=1&modificationDate=1762848987637&cacheVersion=1&api=v2&width=173&height=73)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/Screenshot%25202024-02-04%2520075514.png%3Fversion=1%26modificationDate=1707688556811%26cacheVersion=1%26api=v2%26width=320?version=1&modificationDate=1762848987656&cacheVersion=1&api=v2&width=290&height=123)

**Note:**If streaming is not set up in Solo Feed, the widget will appear in an empty state with a direct link to the well in Solo Feed for easier setup.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/Screenshot%25202024-02-04%2520075627.png%3Fversion=1%26modificationDate=1707689764447%26cacheVersion=1%26api=v2%26width=200?version=1&modificationDate=1762848987676&cacheVersion=1&api=v2&width=174&height=73)

# III. Modes & Icons

![image-20251111-073702.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20251111-073702.png?version=1&modificationDate=1762846633343&cacheVersion=1&api=v2&width=575&height=62)

## **1. Follow Mode**

When Follow mode is selected, the Starlite window will automatically follow the well to the right as new data is few into the project. This allows you to maintain the Starlite view window without having to manually adjust the view or refresh the page as the well continues to drill.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image2024-10-23_9-41-11.png%3Fversion=1%26modificationDate=1729694473901%26cacheVersion=1%26api=v2?version=1&modificationDate=1762845246985&cacheVersion=1&api=v2&width=404&height=47)

## **2. Rewind Mode**

Lets you look back on your well's geosteering history to better understand how those important geosteering decisions were made.

![image-20241024-162619.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241024-162619.png?version=1&modificationDate=1762846654189&cacheVersion=1&api=v2&width=399&height=45)

#### **Using Rewind**

To view the geosteering history of your well, click the Rewind button and **click play** to run the movie, or choose a specific date and time along the timeline to look at a snapshot of your well. Your selected revision time, or snapshot, corresponds to what shows up in your object tree, cross-section view, and what logs existed in your horizontal and vertical tracks.

**Step 1:** Activate Rewind Mode by clicking the 'Rewind' button in the top toolbar above the log headers.

**Step 2:**Choose to play the well forward or in reverse, or manually toggle between frames with the end arrow buttons on the Rewind scale. (Rewind scale is proportional)

**Step 3:**Click the **PDF button** to generate a quick report from your current view while Rewind Mode is toggled on.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/Snag_4cdfaa2.png%3Fversion=1%26modificationDate=1701273972520%26cacheVersion=1%26api=v2?version=1&modificationDate=1762846860282&cacheVersion=1&api=v2&width=425&height=205)![0976562d-d235-454a-b9c5-10f8d86b8f39.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/0976562d-d235-454a-b9c5-10f8d86b8f39.png?version=1&modificationDate=1762846909261&cacheVersion=1&api=v2&width=1280&height=88)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/StarLite_Rewind.gif%3Fversion=1%26modificationDate=1710354312347%26cacheVersion=1%26api=v2%26width=750?version=2&modificationDate=1762846860314&cacheVersion=1&api=v2&width=782&height=585)

## **3. Chat Function**

The chat function is available for the webviewer and allows users to converse in real time. The messages are time stamped and associated with the active lateral. Additionally, these messages can be edited or deleted. The chat window can be left open and moved around the screen or resized.

![image-20241024-162721.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241024-162721.png?version=1&modificationDate=1762847470774&cacheVersion=1&api=v2&width=399&height=45)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/chat%2520alert.png%3Fversion=3%26modificationDate=1651507265331%26cacheVersion=1%26api=v2%26width=1200?version=1&modificationDate=1762847644912&cacheVersion=1&api=v2&width=800&height=276)

The messages can be edited or deleted by clicking on the message.

**A: Chat** - Converse in real time with time stamped messages.

**B: Edit message** - Select a message bubble to edit the message (shows that message has been edited)

**C: Delete message**- Select a message bubble to delete the message.

**D: Alert notification and tab-** If an alert for the lateral has been set, when an alert is triggered, a notification will appear in StarLite above the chat icon, and in the chat window a red number will show beside the alert tab. Select the Alert tab to view the alert.

**E: Alerts**- Alerts that have been triggered will show here. If no alerts have been triggered, the window will inform "No Alerts". (An alert must be set in the Alerts Solo Tool found at solo.cloud landing page or in the Products icon in StarLite)

To manipulated the Chat window, drag around your webviewer window, or resize dragging on the 'three dots' in the lower left corner of the Chat window.

## 4. Settings

#### **A: Auto Steer (GaaS):**

**Log:** choose which lateral log and typelog you would like the algorithm to use to create and AutoSteer (\_AS) Interpretation. The Auto Steer interpretation is off initially in default view, but can be turned on by toggling it on in the settings.

**Typelog:** Chose which typelog to correlate against the lateral well.

**AS Interpretation always on:** If this is toggled on, the AS interpretation will default to being on in the default view.

#### **B: Widgets:**

**Zone Statics Widget:** The widget can be toggled on or off in the Custom View Settings

**Time vs Depth Widget:** Once streaming is configured in Solo Feed with golden traces mapped, the widget displays current Bit & Hole depth along with Rig Activity status and brief information about the recent past.

#### **C: Display Settings**

**Horizontal Scale:** Users can choose between VS and THL for their horizontal scale

**Exaggeration:**Adjust and customize the vertical exaggeration of your view (in Custom View only).

**Vertical Scale:** Toggle between TVD and TVDSS vertical scales (in Custom View only).

**Slice Along:** Chose which object you want to slice seismic or grids along, such as the well, well plan, or sticks.

**Gridlines:** Toggle grid on/off in your cross-section window (in Custom View only).

**Color Trajectory by Slide and Rotate:** If WITSML data is being streamed into the well, and real time data is trace mapped in StarSteer, then the wellbore can be colored based on slide and rotate data. Traces required are hole depth and bit depth, ROP, and RPM. (For additional information, please refer to the note on the right ➡️ )

#### **D: Vertical Track**

**Fill Logs (Horizontal Track Panel):** Toggle your horizontal log fill on/off in your horizontal track.  Note, you will have to set up 'Log Format->Fill' in the StarSteer desktop app for the feature to be displayed (in Custom View only).

**Show Horizons: Toggle your horizons on/off in your vertical track (in Custom View only).**

#### **E: Starred Objects**

**Starred Objects Always ON:** When this toggle is on, the default view will be pre-set with any objects 'Set As Star' in StarSteer. When it's time to switch starred objects in StarSteer, StarLite will automatically display them. (This toggle is only visible if user is in 'Default View')

#### **F: Personal Settings**

**Fill Logs (Vertical and Horizontal Track Panel):** Toggle your vertical log fill on/off in your vertical track.  Note, you will have to set up 'Log Format->Fill' in the StarSteer desktop app for the feature to be displayed (in Custom View only).

#### **Dark Appearance :**

Toggle between light mode and dark mode. StarLite web viewer's dark mode adjusts object color lightness on the fly to be visible on a dark background!

![image-20241024-163727.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241024-163727.png?version=1&modificationDate=1729787849475&cacheVersion=1&api=v2&width=399&height=45)![image-20241024-161244.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241024-161244.png?version=1&modificationDate=1729786367162&cacheVersion=1&api=v2&width=319&height=668)

![image-20241024-173436.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241024-173436.png?version=1&modificationDate=1729791280287&cacheVersion=1&api=v2&width=449&height=240)

* **Hover your mouse pointer over the session** you want to examine.
* A Slide Sheet will appear automatically, providing:

  + Slide/rotate labels
  + Contextual drilling information
* In the same view, you will also see drilling interval details, including:

  + Start and end depths
  + Type of interval (e.g., slide, rotate)

![image (1)-20250718-132240.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image%20(1)-20250718-132240.png?version=2&modificationDate=1756472391349&cacheVersion=1&api=v2&width=501&height=231)

## 5. Solo Products

**Data Manager -**Allows users to manage data in global and virtual projects

**DrillSpot** **-** Web based dashboard combining WITSML data and StarSteer geosteering data

**Solo Feed -** Web based dashboard combining WITSML data and StarSteer geosteering Data

**WITSML Store -** WITSML Store allows users to navigate through the WITSML server and mange Solo Box data aggregators

**SaaS StarSteer** AppStream StarSteer - A non-persistent desktop for remote access to StarSteer

##### **Service Tools:**

**Alerts** - Set up custom alerts for active wells using real-time WITSML and StarSteer geosteering data.

**Activity Log**- Web-based app to review the history of any object in a specific Solo Project.

**Admin Panel**- Manage global projects, users and Solo licenses. Set up organization security.

![image-20241024-163850.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241024-163850.png?version=1&modificationDate=1762847984176&cacheVersion=1&api=v2&width=399&height=45)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/Snag_516d66d.png%3Fversion=1%26modificationDate=1701278747518%26cacheVersion=1%26api=v2?version=1&modificationDate=1762847984203&cacheVersion=1&api=v2&width=300&height=453)

## **6. User Profiles**

This icon will show the active user information including name, role (Manager, Interpreter, Viewer, etc), and email. The user can sign out of StarLite webviewer under this icon.

![image-20241024-164114.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241024-164114.png?version=1&modificationDate=1762848245975&cacheVersion=1&api=v2&width=399&height=48)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/Snag_51d224e.png%3Fversion=1%26modificationDate=1701279160790%26cacheVersion=1%26api=v2?version=1&modificationDate=1762848246001&cacheVersion=1&api=v2&width=282&height=267)

---

# III. Streaming Status

* If trajectory and/or logs are streaming through Solo Feed, the streaming status can be viewed in Starlite. If you hover your mouse over the name of the well, it will tell you when data was last streamed through Solo Feed. If Green, data has recently streamed into the project (less than 10 minutes). If yellow, 10 minutes to 24 hours. If red, more than 24 hours.

* The streaming status can also be seen by hovering your mouse over the well in the object tree.

* In the chose your well selection, the wells that are actively streaming will default to the top of the selection, in alphabetical order. You will be able to see the projects, and wells that are actively streaming.

![image-20241024-165931.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241024-165931.png?version=1&modificationDate=1762862736858&cacheVersion=1&api=v2&width=527&height=70)

![image-20241024-170519.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241024-170519.png?version=1&modificationDate=1762862736889&cacheVersion=1&api=v2&width=375&height=171)

![image-20241024-170644.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241024-170644.png?version=1&modificationDate=1762862736910&cacheVersion=1&api=v2&width=727&height=248)

---

# **IV. Displays**

StarLite now supports displaying seismic and Earth Models, and resistivity inversions. They can be toggled on in the object tree.

![image-20241025-140208.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image-20241025-140208.png?version=1&modificationDate=1729864932121&cacheVersion=1&api=v2&width=549&height=397)

**Slide, Oscillate - Drilling info:** Display slidesheet labels and additional information about drilling intervals on StarLite web

![image (1)-20250718-132240.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/image%20(1)-20250718-132240.png?version=2&modificationDate=1756472391349&cacheVersion=1&api=v2&width=601&height=278)

#### Multi-typewell Geosteering View

View multi-typewell geosteering activity.

1. Add more vertical tracks with the “+” button at the bottom of the vertical tracks
2. Turn on the typewell log for this track, then drag and drop
3. Turn on the lateral well log in each track, then hold the CTRL key while performing drag and drop to each track.

![Multitypewell geosteering.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4790714436/Multitypewell%20geosteering.png?version=1&modificationDate=1760474145562&cacheVersion=1&api=v2&width=588&height=284)