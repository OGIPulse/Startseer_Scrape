# ROGII | Help Resources

Source: https://kb.solo.cloud/Processes+and+Schedules

[Solo Feed /](/Solo+Feed) [Project Exchange](/Project+Exchange)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Processes and Schedules

## **Processes and Schedules**

A process is one transfer between Solo and a connection: what data, which direction, and when it runs. All processes in a project are listed on the Project Exchange tab, grouped by connection.

**Create a process**

* From **+ Connect to Database**, choose a connector and click an available connection. Its first process is created and selected.

![image-20261130-220330.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/image-20261130-220330.png?version=1&modificationDate=1796076212798&cacheVersion=1&api=v2&width=388&height=166)

* To add another process to the same connection, click **+ Add Process** in that connection's group header.

![image-20261130-220406.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/image-20261130-220406.png?version=1&modificationDate=1796076248525&cacheVersion=1&api=v2&width=175&height=120)

**Choose the data**

Select the process to open the bottom pane, then tick the data to transfer.

![image-20261130-220552.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/image-20261130-220552.png?version=1&modificationDate=1796076354489&cacheVersion=1&api=v2&width=760&height=368)

* **From the object tree on the left**: tick Solo objects in the tree, such as well headers, trajectories, interpretations, topsets, target lines and well attributes. Tick a whole group to include objects added to it later; you don't need to reselect them.
* **Petrel Studio and OSDU**: the Solo object tree and the other system's tree appear side by side. See their own pages.
* **WellView**: see the WellView page.

### **Run, stop and manage**

![image-20261130-221955.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/image-20261130-221955.png?version=1&modificationDate=1796077198040&cacheVersion=1&api=v2&width=760&height=47)

| **To** | **Do this** |
| --- | --- |
| Run now | Click ▶. It is disabled with "Select data first" until data is ticked. |
| Stop a run | Click ■ while the process is running, then confirm. |
| Rename | Click this icon next to the process name. For a database process the name is the target table, so you are asked to confirm. |
| Duplicate | Click ⧉ (database processes only). The copy is named "{name} (copy)". |
| Delete | Click the bin and confirm. Deleting a connection's last process also removes its group. |
| Remove a process from this project | In the group header, open **⋯** and choose **Remove from project**. The connection itself isn't deleted, and other projects are not affected. |

![image-20261130-222119.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/image-20261130-222119.png?version=1&modificationDate=1796077281483&cacheVersion=1&api=v2&width=271&height=106)

*image: to remove a process from the project*

Run SSMS and navigate to database tables to view the downloaded data.

![App_Screen_09.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/App_Screen_09.png?version=1&modificationDate=1761835278402&cacheVersion=1&api=v2&width=568&height=281)![App_Screen_11.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/App_Screen_11.png?version=1&modificationDate=1761835278431&cacheVersion=1&api=v2&width=386&height=295)![App_Screen_13.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/App_Screen_13.png?version=1&modificationDate=1761835278472&cacheVersion=1&api=v2&width=608&height=295)

Process can be renamed to update new databases or to add changes to the current existing database

![image-20260531-183620.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/image-20260531-183620.png?version=1&modificationDate=1780252582737&cacheVersion=1&api=v2&width=466&height=72)

## 2. Schedule Jobs and Processing History

### Schedule Jobs

Click the calendar icon to go to schedule jobs or processing history.

1. Select the processing schedule tab to schedule jobs

![Schedule Job.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/Schedule%20Job.png?version=1&modificationDate=1761835278494&cacheVersion=1&api=v2&width=211&height=70)

2. Select the Period to run the schedule on the dates dropdown

![Select Period.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/Select%20Period.png?version=1&modificationDate=1761835278512&cacheVersion=1&api=v2&width=525&height=563)

3. Select the frequency under the Repeat dropdown

![Select Repeat.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/Select%20Repeat.png?version=1&modificationDate=1761835278530&cacheVersion=1&api=v2&width=525&height=563)

4. Toggle the switch into the “on” position to activate the schedule

![Activate the Schedule.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/Activate%20the%20Schedule.png?version=1&modificationDate=1761835278547&cacheVersion=1&api=v2&width=525&height=563)

5. To add more processing schedules, click “Add Schedule” and start again at Step 2.

![Click Add Schedule - Multiple.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/Click%20Add%20Schedule%20-%20Multiple.png?version=1&modificationDate=1761835278565&cacheVersion=1&api=v2&width=525&height=563)![image-20260531-183312.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/image-20260531-183312.png?version=1&modificationDate=1780252394781&cacheVersion=1&api=v2&width=347&height=68)

### Processing History

To go to processing tab: navigate to the task you are watching, you can either click time icon (a) or calendar icon(b).

![image-20260404-195251.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/image-20260404-195251.png?version=1&modificationDate=1775332373875&cacheVersion=1&api=v2&width=469&height=76)

Go to **processing history** tab to see details for each run, including:

* **Processing Time**: start - end timestamps, duration, auto - manual tag, schedule frequency.
* **User**: Solo username of who started or stopped the process or activated the schedule
* **Status**: Processing, Success, Partly processed, Pending, Skipped, Cancelling, Cancelled, Error
* **Details**: short error description (expandable for full detail), includes Trace ID for troubleshooting

![image-20260622-180223.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5424349193/image-20260622-180223.png?version=1&modificationDate=1782151343315&cacheVersion=1&api=v2&width=461&height=478)