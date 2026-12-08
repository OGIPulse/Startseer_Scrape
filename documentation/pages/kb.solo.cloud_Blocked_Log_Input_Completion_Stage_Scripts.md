# ROGII | Help Resources

Source: https://kb.solo.cloud/Blocked+Log+Input+Completion+Stage+Scripts

[StarSteer /](/StarSteer) [Python Script Database /](/Python+Script+Database) [Data Analysis](/Data+Analysis)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

\*\*\*Blocked Log Input Completion Stage Scripts

**Average Log Value Per Completions Stage - Blocked Log Input**  
  
  
Script and Description  
Version 1.0  01/01/2020

This script takes as input a Blocked Log representing Stage Depths (created using the StarSteer Completions Design Template) and another Log with a measured property (such as GR or ROP). It then uses the depths referenced in the Stage Depths Log to calculate the Average of the second Log property across those depths.  
The script outputs a new Blocked Log with the Block width representing Stage Depths and the average property as the height of the Block. The script also outputs a .csv file with the average property value on a per stage basis - as per convention, the output spreadsheet assumes the Toe Stage is Stage 1, with the Heel Stage being the last one.  
  
Please note that some slight errors due to rounding of stage depths may occur!

[![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1443332134/Average%20log%20value%20per%20completion%20stage.txt?version=1&modificationDate=1591979143639&cacheVersion=1&api=v2)

---

## Release Notes

[![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1443332134/Release%20Notes%20--%20Average%20Log%20Value%20Per%20Completion%20Stage.txt?version=1&modificationDate=1591979132005&cacheVersion=1&api=v2)

## Legacy Versions

[![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1443332134/Average%20log%20value%20per%20completion%20stage.txt?version=1&modificationDate=1591979143639&cacheVersion=1&api=v2)

\*\*\*Log Stats per Completion Stage - Blocked Log Input  
**Log Stats per Completion Stage - Blocked Log Input**  
  
This script functions similarly to the "Log Stats per Completion Stage" in that it outputs a spreadsheet with a full range of statistics of a given input log for each stage (average value, +/- 1 Standard Deviation, P10/P50/P90 Values).

The main difference is that rather than taking a topset as input and assuming a constant stage length you can pass the script a pre-defined Blocked Log that has the stage depths defined (please see our [Completions Workflows](https://kb.solo.cloud/2.+Completions+Data+Integration) in the Best Practices section.

Please note, you must have your completions stage depths loaded in as a Blocked Log as described in the link above in order for this script to function properly.

Please note that some slight errors due to rounding of stage depths may occur!  
  
  
[![](/script.png)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1443332134/log_stats_per_completion_stage_blocked_log_input%20(2).ssscript?version=1&modificationDate=1708108708362&cacheVersion=1&api=v2)

## Legacy Versions

##