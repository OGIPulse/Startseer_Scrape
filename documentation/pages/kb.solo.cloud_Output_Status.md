# ROGII | Help Resources

Source: https://kb.solo.cloud/Output+Status

[Solo Feed /](/Solo+Feed) [Streaming Status Tab](/Streaming+Status+Tab)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Output Status

The Streaming Status: Output page provides a view of all output processes and statuses on one page. Users with all roles can view the output processes on this page. Quickly jump to the output configurations for any project.

To navigate to the Output Streaming Status Page, open <https://feed.solo.cloud/> in your web browser, then:

1. Click “Streaming Status”
2. Click “Output”

![FeedOutput StreamingStatus_With steps.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5523931146/FeedOutput%20StreamingStatus_With%20steps.png?version=1&modificationDate=1769012709078&cacheVersion=1&api=v2&width=356&height=185)

## Page Layout

On this page, all output processes for every project will be listed.

The processes are organized from left to right as follows:

1. **Solo Project:** The project for which the Output is configured
2. **Output:** The location of the output. It will display where the output is going, as well as the output source (ie. Snowflake, Local)
3. **Process:** The type of process
4. **Streaming Data:** The data type being streamed
5. **Last Success:** The date and time of the last successful output process
6. **Next Scheduled:** The date and time of the next scheduled output process
7. **Status:** Displays Success, Pending, or Error notification

![FeedOutput StreamingStatus_Layout.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5523931146/FeedOutput%20StreamingStatus_Layout.png?version=1&modificationDate=1769013385306&cacheVersion=1&api=v2&width=356&height=185)

Real-time status indicators now appear on the Streaming Status page of the output. Hover your mouse over each output to see its status. Possible statuses are:

* **Available** — service running, DB connected, license active
* **Unavailable** — service or machine offline
* **Not Configured** — service running but no DB connection set up
* **DB Connection Error** — with specific sub-types (Access Denied, Incorrect connection data, Server not found, Permission denied, Incorrect login or password, Timeout expired, etc.)

![image-20260622-192822.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5523931146/image-20260622-192822.png?version=1&modificationDate=1782156501860&cacheVersion=1&api=v2&width=352&height=168)![image-20260622-192931.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5523931146/image-20260622-192931.png?version=1&modificationDate=1782156571606&cacheVersion=1&api=v2&width=352&height=171)

## Jump to Output Configurations

To jump to an output configuration for a particular project, hover over the “Output” name, and click the pop out button.

This will take you to the [Output page](https://kb.solo.cloud/Output) for this process.

![Streaming Status_Open Output.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5523931146/Streaming%20Status_Open%20Output.png?version=1&modificationDate=1769013488125&cacheVersion=1&api=v2&width=341&height=135)