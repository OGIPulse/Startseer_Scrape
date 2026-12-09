# ROGII | Help Resources

Source: https://kb.solo.cloud/Drillers+Panel+with+heatmaps+and+X-Plot

[DrillSpot /](/DrillSpot) [Modes and Module /](/Modes+and+Module) [Drilling Optimization](/Drilling+Optimization)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Drillers Panel with heatmaps and X-Plot

## Driller’s Panel Interface

* In this widget, we feature a well that is currently active (Well1), meaning it is either in the process of drilling or is already drilling. The additional wells (Well 2, 3 & 4) displayed in this widget should exhibit consistency with the active well, specifically in terms of geological attributes (having a similar geology, field or pad and well design).
* The widget is composed of tracks, with each track exclusively displaying a single type of trace derived from selected wells. By default, three essential traces/tracks, namely ROP (Rate of Penetration), WOB (Weight on Bit), and RPM (Rotations Per Minute), are selected and cannot be removed. However, you have the option to include additional traces by enabling the checkbox in the object tree.
* When you click on the widget, you'll notice a change in the well tree interface. The radio buttons are replaced by checkboxes. In this state, you can select the active well by either double-clicking with the left mouse button or by right-clicking and choosing 'Set Active.' Offset wells can be chosen by ticking the corresponding checkboxes."
* In each track, there's an additional white trace called ‘**Roadmap**’. This trace represents the optimal combination of ROP and other drilling parameters (specifically, WOB and RPM) that result in achieving these ROP values. Within the interface ribbon, you have the ability to set the change step, which determines the constant parameter interval length (in other words, how frequently you want to modify WOB and RPM). The Roadmap is calculated based on the selection of offset wells.
* When you have three or more wells selected, the scene can become visually cluttered. To address this, you can enhance clarity by deactivating the visualization of a specific well through the legend bar. When you disable the visualization of a well, its corresponding curves will no longer be displayed in the widget, but they will still be considered in the generation of roadmap curves.
* In the current widget version, certain prerequisites must be met for it to function correctly. For the active well, ***you need a starred wellplan as well as the starred wellplan’s topset with depth traces mapped to visualize Real-time (RT) values***. Additionally, for the offset wells, ***you should have RAC, trajectory, and the starred well's topset.***
* There are two domains in Driller's Panel widget, “TVT” and “MD” domain. It is recommend to use **TVT** mode in **horizontal sections** for more precise roadmap forecast.

![Drillers Panel Wide.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776446/Drillers%20Panel%20Wide.png?version=1&modificationDate=1773629773121&cacheVersion=1&api=v2&width=606&height=440)![MD Set Active.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776446/MD%20Set%20Active.png?version=1&modificationDate=1773629773143&cacheVersion=1&api=v2&width=592&height=261)

## Trace Heatmap

You can fill the trace with a heatmap constrained by customizable values.

1. Click the header of the Trace to adjust settings in the toolbar.
2. Set Min-Max values, and turn the button to the “On” position

![Heatmap.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776446/Heatmap.png?version=1&modificationDate=1773629773158&cacheVersion=1&api=v2&width=590&height=334)

## X-Plot

The X-Plot widget allows the user to visualize relationships between two sets of data. This is done using log traces with the ability to filter using MD cutoffs.

To create a Crossplot:

* To create the Days vs Depth widget, click on Dashboard -->Click on “Add New Widget” → Select the X-Plot from the list of the available widgets.

* This will open a new widget that can be resized on your dashboard and will be blank until the user selects the traces for display

* There are 2 methods for adding curves to the Crossplot widget

  + You can click on traces from the object tree. These are added in the X-axis first followed by Y-axis
  + You can manually drag the trace from the object tree onto the desired axis

To limit the data by MD:

Have the Crossplot active then go to the MD drop down menu in the Ribbon. From here you can manually slide the Min and Max MD values for filtering the data.

The histogram bars are calculated based upon the data inside the gridlines. These gridlines are automatically scaled.

You can rescale the axes by using the scroll wheel while your cursor is on that specific axis.

You can view the plotted data in MD or TVT domain and can be filtered by Depth, Rig Activity or Tops.

**Filter:** Select either Tops or Rig activity and also you have the opportunity to select which top(s) / activity(ies) you want to show in the plot.

**Highlight:** By clicking on the top or the rig activity you need to highlight.

![image-20241219-144555.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776446/image-20241219-144555.png?version=2&modificationDate=1773630038680&cacheVersion=1&api=v2&width=348&height=78)![image-20241219-144828.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776446/image-20241219-144828.png?version=2&modificationDate=1773630038741&cacheVersion=1&api=v2&width=348&height=195)![image-20241219-150752.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776446/image-20241219-150752.png?version=2&modificationDate=1773630038774&cacheVersion=1&api=v2&width=348&height=372)![image-20241219-151240.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776446/image-20241219-151240.png?version=2&modificationDate=1773630038807&cacheVersion=1&api=v2&width=348&height=192)![image-20241219-151809.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776446/image-20241219-151809.png?version=2&modificationDate=1773630038840&cacheVersion=1&api=v2&width=348&height=221)![image-20250116-114112.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776446/image-20250116-114112.png?version=2&modificationDate=1773630038878&cacheVersion=1&api=v2&width=356&height=175)![image-20250116-113729.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776446/image-20250116-113729.png?version=2&modificationDate=1773630038916&cacheVersion=1&api=v2&width=356&height=175)