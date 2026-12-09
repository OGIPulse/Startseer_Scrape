# ROGII | Help Resources

Source: https://kb.solo.cloud/Driller+s+Panel

[DrillSpot /](/DrillSpot) [Archive (old articles) /](/Archive+old+articles) [Monitoring Zone](/Monitoring+Zone)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Driller's Panel

## Driller’s Panel Interface

* In this widget, we feature a well that is currently active (Well1), meaning it is either in the process of drilling or is already drilling. The additional wells (Well 2, 3 & 4) displayed in this widget should exhibit consistency with the active well, specifically in terms of geological attributes (having a similar geology, field or pad and well design).
* The widget is composed of tracks, with each track exclusively displaying a single type of trace derived from selected wells. By default, three essential traces/tracks, namely ROP (Rate of Penetration), WOB (Weight on Bit), and RPM (Rotations Per Minute), are selected and cannot be removed. However, you have the option to include additional traces by enabling the checkbox in the object tree.
* When you click on the widget, you'll notice a change in the well tree interface. The radio buttons are replaced by checkboxes. In this state, you can select the active well by either double-clicking with the left mouse button or by right-clicking and choosing 'Set Active.' Offset wells can be chosen by ticking the corresponding checkboxes."
* In each track, there's an additional white trace called ‘**Roadmap**’. This trace represents the optimal combination of ROP and other drilling parameters (specifically, WOB and RPM) that result in achieving these ROP values. Within the interface ribbon, you have the ability to set the change step, which determines the constant parameter interval length (in other words, how frequently you want to modify WOB and RPM). The Roadmap is calculated based on the selection of offset wells.
* When you have three or more wells selected, the scene can become visually cluttered. To address this, you can enhance clarity by deactivating the visualization of a specific well through the legend bar. When you disable the visualization of a well, its corresponding curves will no longer be displayed in the widget, but they will still be considered in the generation of roadmap curves.
* In the current widget version, certain prerequisites must be met for it to function correctly. For the active well, ***you need a starred wellplan as well as the starred wellplan’s topset with depth traces mapped to visualize Real-time (RT) values***. Additionally, for the offset wells, ***you should have RAC, trajectory, and the starred well's topset.***
* There are two domains in Driller's Panel widget, “TVT” and “MD” domain. It is recommend to use **TVT** mode in **horizontal sections** for more precise roadmap forecast.

![Drillers Panel Wide.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4225302689/Drillers%20Panel%20Wide.png?version=1&modificationDate=1762294270614&cacheVersion=1&api=v2&width=606&height=440)

![MD Set Active.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4225302689/MD%20Set%20Active.png?version=1&modificationDate=1762294336121&cacheVersion=1&api=v2&width=592&height=261)

## Trace Heatmap

You can fill the trace with a heatmap constrained by customizable values.

1. Click the header of the Trace to adjust settings in the toolbar.
2. Set Min-Max values, and turn the button to the “On” position

![Heatmap.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4225302689/Heatmap.png?version=2&modificationDate=1762294553555&cacheVersion=1&api=v2&width=590&height=334)