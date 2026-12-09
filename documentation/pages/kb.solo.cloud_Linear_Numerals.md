# ROGII | Help Resources

Source: https://kb.solo.cloud/Linear+Numerals

[DrillSpot /](/DrillSpot) [Modes and Module /](/Modes+and+Module) [Real time monitoring](/Real+time+monitoring)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Linear / Numerals

This section provides an overview of DrillSpot’s Linear and Numerals widgets — including how to add and configure tracks, visualize logs, messages, and tops, and fine‑tune settings for effective real‑time drilling analysis.

In this article:

## Linear Widget

The **Linear Widget** displays real-time drilling data with respect to both time and depth. It can visualize multiple different tracks at once, all while being fully customizable.

**Commonly Used Logs:** Commonly used logs for this widget are those where users would like to see how they vary over a period of time or depth range. Examples are Gas, ROP, Torque, RPM, Gamma Ray, and Weight on Bit.

**Main Benefit:** The benefit of the Linear widget is that users can see how multiple logs vary either with time or depth. It is also very useful for comparing log traces beside each other or when looking to see how certain logs have responded throughout drilling.

![image-20260403-030301.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260403-030301.png?version=1&modificationDate=1775185385873&cacheVersion=1&api=v2&width=563&height=293)

---

### **Adding Linear Widget**

**1.** Under the **Window** tab click **Add New Widget** and select **Linear** from the drop-down menu.

**2.** Click and hold the header of the **Linear widget**, then drag it to any corner of the window. This allows users to fully customize the data displayed within the **Linear widget**

**3.** Adjust the size of the **Linear widget** by clicking the **resize button**.

![image-20260320-071644.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260320-071644.png?version=1&modificationDate=1773991009232&cacheVersion=1&api=v2&width=563&height=486)![image-20260320-073557.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260320-073557.png?version=1&modificationDate=1773992163321&cacheVersion=1&api=v2&width=563&height=179)![image-20260320-073912.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260320-073912.png?version=1&modificationDate=1773992355771&cacheVersion=1&api=v2&width=563&height=108)

---

### **Visualizing Log curves**

Child traces in the **Object Tree**: available traces are shown in the **Object Tree** under a well with a quick link to **Solo Feed**. It is possible to add traces to the **Linear widget** from the tree.

![image-20241204-165136.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20241204-165136.png?version=1&modificationDate=1733331099895&cacheVersion=1&api=v2&width=307&height=451)

Traces that have been linked ([**Drillspot Trace Mapping**](#)) can now be **(A)** dragged and dropped into the widget for display. Alternatively, click a track in the widget and then check the traces they would like to add.

Clicking the header for the log **(B)** will display the **Log Edit menu** at the top of your screen.

**Log Edit Menu**

**A)** Units of the log

**B)** The range of the track and the filling color

**C)** Adjust the color, line weight, and line type along with the scale range you would like for your log trace.

**D)** Filling color of the trace

**E)** Set the decimal place values that display when hovering over your log trace.

**F)** Set Alerts with Sound Notifications

**G)** Delete the log trace

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20231025-194529.png?version=1&modificationDate=1698263132830&cacheVersion=1&api=v2&width=447&height=386)

![image-20260403-031310.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260403-031310.png?version=1&modificationDate=1775185994159&cacheVersion=1&api=v2&width=563&height=61)![image-20260403-032030.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260403-032030.png?version=1&modificationDate=1775186433701&cacheVersion=1&api=v2&width=280&height=477)![image-20260403-032128.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260403-032128.png?version=1&modificationDate=1775186490505&cacheVersion=1&api=v2&width=205&height=216)

---

### **Visualizing WITSML Messages on the Linear Widget**

To visualize **Messages** on the Linear Widget:

1. On the Object tree, click the **Messages** tab

2. Select the **Message Object**

Once it’s selected, it will be displayed on the desired Linear track.

For the ‘Message’ object to be displayed, the WITSML server will have to support WITSML messages, and the Messages will also have to be available on the WITSML Server.

![image-20240124-185827.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20240124-185827.png?version=1&modificationDate=1706122712350&cacheVersion=1&api=v2&width=714&height=528)

### **Visualizing Tops on the Linear Widget**

To visualize the tops on the **Linear widget**:  
Tick the **Topset** in the **Object Tree**.

To ensure proper functionality of this feature, it is necessary to mark the **Topsets** as '**Starred**' within the **StarSteer** project.

### **Visualizing Comments on the Linear Widget**

To visualize the comments on the **Linear widget**:

1. Enable **Comments** nested under the well within the **Object tree**. **Comments** can be created by right-clicking on the well and going to **New**, **Comments**.
2. Drag and drop the **Comments** to change their location on the **Linear widget**.

![image-20260407-061029.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260407-061029.png?version=1&modificationDate=1775542229938&cacheVersion=1&api=v2&width=563&height=241)

![image-20260407-061008.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260407-061008.png?version=1&modificationDate=1775542211465&cacheVersion=1&api=v2&width=563&height=329)

### **Quick Edit Widget**

Edit settings of Linear widget in the top menu:  
**A)** Add track

**B)** Change the domain

**C)** Adjust visualization

**D)** Set a time range

Alternatively, use the scroll wheel while hovering over the Linear Widget to pan to different time intervals. Hold down CNTRL while using the scroll wheel to increase or decrease the time range.

Date ranges are currently limited to a two week interval.

**E)** Remove widget

**2: Move Widget Option:**The Cross-Haired arrows appear when hovering your mouse over the top area of the widget. Left click and hold to reposition the the widget in the Zone.

**3: Add / Delete Track Option:**The plus sign **'+'** located in the bottom right-hand corner of the furthest right track and the trash can icon in each track allow users to add or delete tracks to their current Linear widget.  **Setting Up Tracks** After the linear widget has been created, you can add multiple tracks to it by clicking on the **'+'** sign down below on the right hand side. Conversely, you can delete a track by selecting the trash icon.

**5: Resize Track Width:** Opposing arrows appear when clicking and holding down the left mouse button over the track edges to resize the tracks width.

![image-20260407-051949.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260407-051949.png?version=1&modificationDate=1775539189722&cacheVersion=1&api=v2&width=563&height=86)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20221006-180537.png?version=1&modificationDate=1665079539960&cacheVersion=1&api=v2&width=204&height=361)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20230718-201346.png?version=1&modificationDate=1689711223867&cacheVersion=1&api=v2&width=374&height=393)

![image-20240124-173132.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20240124-173132.png?version=1&modificationDate=1706117496584&cacheVersion=1&api=v2&width=514&height=200)

![image-20240124-175007.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20240124-175007.png?version=1&modificationDate=1706118612800&cacheVersion=1&api=v2&width=518&height=402)

---

### **Alerts with Sound Notifications**

To turn on sound notifications;

1. Click on the **Gear** icon at the top right of the screen.
2. Toggle on **“Sound Notifications”**.
3. Click on the trace header to activate the **Trace setting Ribbon**.

   1. Here you can set your high/low, min/max settings to activate an alarm.
   2. Toggle on the **alerts button**.

![image-20260407-053233.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260407-053233.png?version=1&modificationDate=1775539953996&cacheVersion=1&api=v2&width=563&height=161)![image-20260407-053147.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260407-053147.png?version=1&modificationDate=1775539909201&cacheVersion=1&api=v2&width=208&height=213)![image-20250501-200252.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20250501-200252.png?version=1&modificationDate=1746129775038&cacheVersion=1&api=v2&width=508&height=533)![image-20260407-053445.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260407-053445.png?version=1&modificationDate=1775540085753&cacheVersion=1&api=v2&width=563&height=48)

## Numeral Widget

The Numeral Widget displays the current value or last 4 values of a particular curve. It features two modes, The **Simple** mode and the **Discrete** mode.

The **Simple mode** shows the current value of a curve. It is the default mode when a curve gets assigned to a Numeral widget.

To Setup the Numeral Widget:

1. Click the **Window** tab at the top left hand corner of the screen and **Add New Widget** button, this should show all available widgets
2. Select **Numeral** widget. You can add as many numeral widgets as possible onto a Zone.

### **Alerts with Sound Notifications**

1. Set alerts on the **Numeral Widget** to different colors when the value is lower or higher than the required value.

2. Alerts now have sound enabled to help draw attention when needed. The alarm can be silenced: click the **Gear icon** in the upper right-hand corner of the screen → Turn off sound notifications

![image-20260403-021851.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260403-021851.png?version=1&modificationDate=1775182736266&cacheVersion=1&api=v2&width=563&height=394)

![image-20260403-023158.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260403-023158.png?version=1&modificationDate=1775183522930&cacheVersion=1&api=v2&width=563&height=579)

![image-20260403-025157.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260403-025157.png?version=1&modificationDate=1775184721449&cacheVersion=1&api=v2&width=563&height=150)

![image-20260403-025227.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3761832129/image-20260403-025227.png?version=1&modificationDate=1775184749984&cacheVersion=1&api=v2&width=235&height=217)