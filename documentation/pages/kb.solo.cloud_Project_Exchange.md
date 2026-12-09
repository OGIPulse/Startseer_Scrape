# ROGII | Help Resources

Source: https://kb.solo.cloud/Project+Exchange

[Solo Feed](/Solo+Feed)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Project Exchange

Project Exchange moves project data in bulk between Solo and other systems: databases, Petrel Studio, OSDU and WellView... Well Streaming keeps a live feed for one well. Project Exchange runs processes across a whole project, on demand or on a schedule.

**Note:** before November 9, 2026, this was split into separate **Output** and **Exchange** tabs, and WellView was set up in Well Streaming. All three are now on the Project Exchange tab.

![image-20261126-233956.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423104015/image-20261126-233956.png?version=1&modificationDate=1795736398053&cacheVersion=1&api=v2&width=760&height=405)

### **What you can connect**

Click **+ Connect to Database** to see the connectors your company is licensed for. Each one shows which way the data moves:

| **Connector** | **Direction** | **Connects through** |
| --- | --- | --- |
| MS SQL Server, PostgreSQL, Snowflake, Databricks | From Solo | Solo Service on your PC, or a cloud database |
| Petrel Studio | Two-way | Solo Service on your PC |
| OSDU | Two-way | A connection added in Project Exchange |
| WellView | To Solo | A WellView connection added in Project Exchange |
| Kingdom, Petra, GeoGraphix | To Solo | Solo Service on your PC |

![image-20261126-234021.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423104015/image-20261126-234021.png?version=1&modificationDate=1795736422677&cacheVersion=1&api=v2&width=392&height=544)

### **How the screen works**

1. **+ Connect to Database** opens a two-level menu. Choose a connector, then a server or connection. Clicking an available connection creates your first process for it.
2. The **processes table** lists every process, grouped by connection. Each row shows its status, schedule and last run.
3. Select a process to open the **bottom pane** and choose its data. For a From Solo process, you pick Solo objects. For Petrel Studio and OSDU, you see both trees side by side. For WellView, you pick the wells coming into Solo.

![image-20261126-234127.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423104015/image-20261126-234127.png?version=1&modificationDate=1795736489435&cacheVersion=1&api=v2&width=352&height=227)![image-20261126-234145.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423104015/image-20261126-234145.png?version=1&modificationDate=1795736507559&cacheVersion=1&api=v2&width=352&height=32)

![image-20261126-234158.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423104015/image-20261126-234158.png?version=1&modificationDate=1795736520681&cacheVersion=1&api=v2&width=352&height=170)

A green dot means a connection is working. Red means its last check failed; hover for the reason. Grey means it isn't set up or is turned off.

![image-20261126-234215.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423104015/image-20261126-234215.png?version=1&modificationDate=1795736536696&cacheVersion=1&api=v2&width=760&height=214)