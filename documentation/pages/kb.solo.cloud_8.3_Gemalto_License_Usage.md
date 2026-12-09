# ROGII | Help Resources

Source: https://kb.solo.cloud/8.3+Gemalto+License+Usage

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [8. Licensing](/8.+Licensing)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

8.3 Gemalto License Usage

The steps to track the license usage are the following:

* History of usage the license can be accessed on <http://localhost:1947/_int_/log.html?count=100> or locally in log-files for each day here - C:\Program Files (x86)\Common Files\Aladdin Shared\HASP\log
* Before that these checkboxes should be ON:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1438449748/Snag_b53918d.png?version=1&modificationDate=1562271944068&cacheVersion=1&api=v2&width=452&height=250)

* In “Edit Log parameters” should be inserted - **{timestamp},{clientid},{function},feature({featureid}),{sessiondurationsec}{newline}**
* The logs are saved for each day when the licenses are used. A log can be converted to a csv-spreadsheet and opened in Excel.
* There are two “features” – 1 and 0. Only feature(0) is responsible for total usage of license, feature(1) is when different modules inside StarSteer are in use. All the standard modules are under feature(1). Later, features will be added for additional tools in StarSteer.
* Logs cannot be cleaned with Gemalto, so you should take the logs files and process them in Excel.
* Under ‘function’ there is ‘LOGIN\_EX’ and ‘LOGOUT’ that have useful info. ‘LOGIN\_EX / feature(0)’ will be logged in a file when one StarSteer instance is open. When you open three StarSteer instances, then three rows ‘LOGIN\_EX / feature(0)’ will be created and the time is counting.
* When you close a StarSteer project, a row with ‘LOGOUT / feature(0)’ will be written. It is difficult to differentiate which session is closed automatically, only total times of usage can be counted.
* Time of using the license is counted in seconds at the time of LOGOUT.

Attached is an example how a log can be viewed in excel and an example of a log-file.

The data is filtered in PivotTable. There you can see what user how many times used licenses (opened different projects) and how much time in seconds he spent when logged out.

When new data for a day is available, it should be pasted in the spreadsheet, and PivotTable should be refreshed.

[![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1438449748/2019_07_03_access.log?version=1&modificationDate=1562272436530&cacheVersion=1&api=v2)[![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1438449748/Gemalto%20license%20usage.xlsx?version=1&modificationDate=1562272437065&cacheVersion=1&api=v2)