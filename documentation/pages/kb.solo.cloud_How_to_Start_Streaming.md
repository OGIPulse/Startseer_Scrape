# ROGII | Help Resources

Source: https://kb.solo.cloud/How+to+Start+Streaming

[Solo Feed /](/Solo+Feed) [Well Streaming](/Well+Streaming)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

How to Start Streaming

## Overview

As of the November 12, 2026 release, Solo Feed **Input** is now **Well Streaming**: one screen per well where you drag objects from a source onto the object they should feed, and streaming starts on drop.

The old flow split streaming across separate tabs (Trajectory, StarSteer, DrillSpot, DrillSpot Sections), so it was often unclear where a given object went, for example how to get a DDR to Boss Dashboard. The new flow is organized by *what* you stream, not *which product* it lands in. Every object lands in Solo and is available to all Solo products.

Well Streaming is for live, per-well connections. Bulk, project-level transfers (Output and Exchange) are in **Project Exchange.**

![image-20261112-160745.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261112-160745.png?version=1&modificationDate=1794499666509&cacheVersion=1&api=v2&width=760&height=270)

*The new Well Streaming screen: well tree on the left, Solo data types in the middle, source data on the right.*

## What you can stream

Any object your source provides appears on the screen as a drop target.

* Trajectory
* Logs
* DDR
* Mudlogs
* Image Logs
* Mud Report
* Rig Memos
* Sections & Runs
* Traces (depth and time)
* Slide Sheets

If the source does not carry an object, there is nothing to drag for it.

## Video Guide

[Your browser does not support the HTML5 video element](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/solo-feed-well-streaming-voice.mp4)

<https://youtu.be/IbNfQBHAQfE?si=wtel4sNQmtJAXmwx>

Watch the video for step-by-step explanations, or follow the written guide below.

## How to start streaming

1. In Solo Feed, open **Well Streaming** and select the well in the tree on the left.
2. Click **Add** next to **Source** and connect a source (for example WITSML). The screen splits in two: Solo's data types on the left, the source's data on the right.
3. Find what you need on the right. Use search, the object-type icons, and **Hide empty** or **Hide mapped** to narrow the list.
4. Drag an item from the right onto its data type on the left. The target lights up with "Drop to add to Trajectory" (or Logs, and so on). You can also just click items on the right and the curves will be automatically selected on the left side for streaming without dropping.
5. To add data in bulk, drag a whole folder from the source, for example a log folder onto **Logs**.
6. Streaming starts as soon as the item lands or clicked. There is no separate **Start streaming** button, and the **Updated** column shows how recently data arrived.

![image-20261112-161409.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261112-161409.png?version=1&modificationDate=1794500050090&cacheVersion=1&api=v2&width=760&height=270)

*Step 4: drag from the source on the right onto the Solo data type on the left.*

![image-20261112-161832.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261112-161832.png?version=1&modificationDate=1794500312818&cacheVersion=1&api=v2&width=760&height=270)

*Step 5: drag a whole folder to add its data in bulk.*

![image-20261112-162303.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261112-162303.png?version=1&modificationDate=1794500583943&cacheVersion=1&api=v2&width=760&height=270)

*Step 6: streaming starts on drop; the Updated column shows the last data received.*

**Adding curves to a running stream.** You can add curves to a stream that is already running. Curves that are already streaming keep going; nothing restarts.

**Time and depth logs come in pairs.** When you drop a time or depth log onto a trace, Solo Feed also adds the matching log of the other index from the same source.

To stream several logs at once, hold **Ctrl**, select the curves, and drag them together. You can also apply a saved **template** to match source curves automatically instead of dragging them one by one.

## Managing a stream

| **To** | **How** |
| --- | --- |
| Stop streaming an object | Remove it from its target. The data already in Solo stays; only the stream stops. Drag it back to restart. |
| Pause or resume a trajectory or logs stream | Use the pause control on the trajectory or logs, then resume it the same way. |
| Change how new data is written | Use the mode selector beside the data type: |
| Shift log data | Set an offset on the log. |
| Rename a log | Use the rename option. It is moving to the left-hand panel. |
| Restart DrillSpot traces | Pick a full restart, new data only, or restart from a set time or depth. |
| Edit Rig, Spud Date or API | Edit them in the object tree. Changes are saved to the well's Solo attributes. |

![image-20261112-200936.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261112-200936.png?version=1&modificationDate=1794514179167&cacheVersion=1&api=v2&width=752&height=280)

*To pause logs streaming (the same button applies for trajectory streaming)*

![image-20261130-213349.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261130-213349.png?version=1&modificationDate=1796074431134&cacheVersion=1&api=v2&width=482&height=105)

*To edit well attributes like API, Rig name and Spud Date*

![image-20261112-163335.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261112-163335.png?version=1&modificationDate=1794501216711&cacheVersion=1&api=v2&width=760&height=274)

*Each data type has its own mode: Trajectory can be set to Merge, Append or Replace while Logs have options of Append or Merge. Choose the correct mode for your streaming needs.*

Locked objects in StarSteer show a lock in Solo Feed and cannot be streamed.

![image-20261112-170158.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261112-170158.png?version=1&modificationDate=1794502920041&cacheVersion=1&api=v2&width=760&height=229)

## Private wells

New wells are private by default. To change the default for a project, open **Settings** icon at the top right corner of your screen:

![image-20261130-213635.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261130-213635.png?version=1&modificationDate=1796074597903&cacheVersion=1&api=v2&width=282&height=61)

## Also in this release

* **Folder object counts:** folders in the Well Streaming object tree show how many objects they hold.
* **Floating-license access control:** Admins can limit Solo Feed access for users on floating licenses by adding Feed Input under Restricted Licenses. A restricted user sees a message to contact their administrator instead of the data.

![image-20261112-163446.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261112-163446.png?version=1&modificationDate=1794501286192&cacheVersion=1&api=v2&width=760&height=270)

*Folders, including nested ones, show how many objects they hold.*

![image-20261112-163636.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261112-163636.png?version=1&modificationDate=1794501396537&cacheVersion=1&api=v2&width=760&height=270)

*Admins add Feed Input under Restricted Licenses.*

![image-20261112-163717.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6778224653/image-20261112-163717.png?version=1&modificationDate=1794501437688&cacheVersion=1&api=v2&width=760&height=270)

*What a restricted floating-license user sees.*