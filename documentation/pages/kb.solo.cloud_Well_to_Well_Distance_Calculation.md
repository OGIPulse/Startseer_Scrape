# ROGII | Help Resources

Source: https://kb.solo.cloud/Well+to+Well+Distance+Calculation

[StarSteer /](/StarSteer) [Python Script Database /](/Python+Script+Database) [Other](/Other)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Well to Well Distance Calculation

\*\*\*Description\*\*\*

Script calculates distances between subsequent pairs of wells i.e. Well 1 --> Well 2, Well 2 --> Well 3, Well 3 --> Well 4, etc.

[![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2697986069/well_to_well_distance.ssscript?version=1&modificationDate=1672245036406&cacheVersion=1&api=v2)

Legacy Scripts

\*\*\*Description\*\*\*

\*\*\*This script will analyze the distance between two wells and find the closest point between them. The first well defined will be iterated through by SURVEY - the script will find the MD point in the 2nd well which is closest to each Survey in the first (within a tolerance defined by the sample rate)  
\*\*\*Once the script has calculated the distances of each pair (based on the surveys of the first well) it will print out the closest point at the bottom of the output.

.ssscript file:                                                                   .txt file:

[![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2697986069/Well%20to%20Well%20Distance-Spreadsheet%20Output.ssscript?version=1&modificationDate=1611291707540&cacheVersion=1&api=v2)                    [![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2697986069/Well%20to%20Well%20Distance%20-%20Spreadsheet%20Output.txt?version=1&modificationDate=1611291781024&cacheVersion=1&api=v2)