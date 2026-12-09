# ROGII | Help Resources

Source: https://kb.solo.cloud/Cloud+Databases

[Solo Feed /](/Solo+Feed) [Project Exchange](/Project+Exchange)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Cloud Databases

If Solo can reach your database over the internet, connect it straight from Project Exchange. No desktop app is needed. Supported: MS SQL Server, Snowflake and Databricks. Your company needs the Feed Cloud Output license.

To access Solo Feed Output SaaS, please ensure you have the Feed Cloud Output license assigned to your company’s account. This can be configured by your Account Executive.

## **Add a cloud database**

* Open your project in feed.solo.cloud and go to **Project Exchange**.
* Click **+ Connect to Database** and choose the database type.
* Click **+ Add New Database** at the bottom of the list. A side panel opens.
* Fill in the fields for your database and save.
* The database appears in the list. Click it to create your first process.
* To change or delete it later, hover over it in the same list and choose **Edit** or **Delete**. Delete warns you if other projects use it.

![image-20261203-152555.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423202311/image-20261203-152555.png?version=1&modificationDate=1796311558180&cacheVersion=1&api=v2&width=352&height=242)![image-20261203-152913.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423202311/image-20261203-152913.png?version=1&modificationDate=1796311755429&cacheVersion=1&api=v2&width=352&height=327)

## Setting up a new MS SQL connection

Go to feed.solo.cloud in browser

1. Click on Project Exchange
2. Click on Connect to Database, choose MS SQL server tab. A list of the existing servers/connections shows up.
3. Click Add New Database

![image-20261203-153655.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423202311/image-20261203-153655.png?version=1&modificationDate=1796312218267&cacheVersion=1&api=v2&width=352&height=319)

4. Select MS SQL
5. Enter the Host name, Port, Database name.. and required login credentials. Choose your connection name.
6. Click Connect

![image-20261203-153915.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423202311/image-20261203-153915.png?version=1&modificationDate=1796312358064&cacheVersion=1&api=v2&width=352&height=247)

7. The Output will show the connection in the server list under MS SQL Server tab

![image-20261203-154434.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423202311/image-20261203-154434.png?version=1&modificationDate=1796312677289&cacheVersion=1&api=v2&width=352&height=329)

## Setting up a new connection for Snowflake

Go to feed.solo.cloud in browser

1. Click on Project Exchange
2. Click Connect to Database, choose Snowflake
3. Click Add New Database

![image-20261203-155108.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423202311/image-20261203-155108.png?version=1&modificationDate=1796313071125&cacheVersion=1&api=v2&width=352&height=250)

4. Select Snowflake
5. Enter Account ID, Database name, Username, Schema. Enter the Private Key. For instructions on generating a Private Key for Snowflake, please refer to this page: <https://docs.snowflake.com/en/user-guide/key-pair-auth#generate-the-private-keys>.
6. Click Connect

![image-20261203-155403.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423202311/image-20261203-155403.png?version=1&modificationDate=1796313245448&cacheVersion=1&api=v2&width=352&height=331)

For a snowflake profile to fully process, these permissions will need to be granted;

GRANT USAGE ON DATABASE <db> TO ROLE <role>;  
GRANT USAGE ON SCHEMA <db>.<schema> TO ROLE <role>;  
GRANT USAGE ON WAREHOUSE <warehouse> TO ROLE <role>;  
GRANT CREATE TABLE ON SCHEMA <db>.<schema> TO ROLE <role>;  
GRANT CREATE PIPE ON SCHEMA <db>.<schema> TO ROLE <role>;

In addition to the above, the role will require:

* **OWNERSHIP** on the appropriate objects, as required for the processing operations.
* **USAGE** permission on the Snowflake warehouse.

## Databricks

The same steps required for setting new connection with Databrick

![image-20261203-162506.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423202311/image-20261203-162506.png?version=1&modificationDate=1796315108176&cacheVersion=1&api=v2&width=352&height=336)