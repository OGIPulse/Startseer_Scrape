# ROGII | Help Resources

Source: https://kb.solo.cloud/Percentage+of+Well+Above+Cutoff

[StarSteer /](/StarSteer) [Python Script Database /](/Python+Script+Database) [Log Operations](/Log+Operations)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

\*\*\*Percentage of Well Above Cutoff

Percentage of Well above Cutoff V 1.2 03/28/2024 Author AP

[https://kb.solo.cloud/\*\*\*Percentage+of+Well+Above+Cutoff](https://kb.solo.cloud/***Percentage+of+Well+Above+Cutoff)

\*\*\*Requirements\*\*\*

Minimum StarSteer Requirements StarSteer: 2023.3

Python Library Requirements: None

\*\*\*Description\*\*\*

This script will output the rough percentage of your wellbore that was drilled within a certain zone based on a hard MWD Log Cutoff. Essentially it will loop through the MWD Log and keep a running count of the values above a certain cutoff, then divide that count by the length of the array, resulting in a percentage. This method assumes a constant step rate, and outputs the resulting percentage in the console window. Be sure to define both the cutoff value and the starting point for the condition to be checked (i.e. the Heel MD).

[![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1443266699/Percentage%20of%20Well%20above%20Cutoff%20(5).ssscript?version=1&modificationDate=1712772850307&cacheVersion=1&api=v2)  
  
  
  
Legacy  
  
V 1.1 10/03/2021 Author AP

#\*\*\*Description\*\*\*  
#This script will output the rough percentage of your wellbore that was drilled within a certain zone based on a hard MWD Log Cutoff. Essentially it will loop through the MWD Log and keep a running count of the values above a certain cutoff, then divide that count by the length of the array, resulting in a percentage. This method assumes a constant step rate, and outputs the resulting percentage in the console window. Be sure to define both the cutoff value, the starting point, and the ending point for the condition to be checked (i.e. the Heel MD to Toe MD). -written by Andrei Popescu

[![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1443266699/Percentage%20of%20Well%20Above%20Cutoff.ssscript?version=2&modificationDate=1650910354729&cacheVersion=1&api=v2)