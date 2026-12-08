# ROGII | Help Resources

Source: https://kb.solo.cloud/8.+Creating+Sidetracks

[StarSteer /](/StarSteer) [Best Geosteering Practices /](/Best+Geosteering+Practices) [Geosteering Articles](/Geosteering+Articles)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

8. Creating Sidetracks

This article will guide users through some of the best practices when creating **sidetrack** wells in StarSteer. Using Python, we can quickly and easily create new sidetracks with the help of the [Create Sidetrack](/Create+Sidetrack) script.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3499327554/image-20211101-162328.png?version=1&modificationDate=1635783810393&cacheVersion=1&api=v2)

---

## Using the Python Script

Whether you have several planned legs or an unexpected sidetrack, it’s easy to create new wellbores with the help of the Create Sidetrack python script. Running the script lets you create a desired amount of wellbores back to a specified MD point. These new well objects are then available in the Object Tree. This example will run through how to create multiple new wellbores from a common MD.

In the past, a user would have to make a copy of a well, then manually delete surveys, logs, and interpretations back to their sidetrack MD point. Follow these steps to quickly create new wellbores:

---

**Step 1:** Open the [Python calculator](/6.3+Python+Calculator) (a), open Templates (b), open the Interpretation Operations folder (c), then copy/paste the Create Sidetrack script to make it editable (d/e).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3499327554/image-20211101-161315.png?version=1&modificationDate=1635783197987&cacheVersion=1&api=v2)

**Step 2:** Double-click each cell in the Value column to make edits.

Row 1: Enter the well(s) to create a sidetrack from.  
Row 2: Define the MD kick-off point for the new wellbore.  
Row 3: Define the number of sidetracks for the well(s) in Row 1. In this example, I have 5 planned sidetracks from a depth of 3150.0MD.  
Rows 4-7: Specify True/False if you would like to copy curves/logs, image logs, horizons, and geosteering segments over to the new wellbores.

Once ready, click the **‘Run’** button.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3499327554/image-20211101-161507.png?version=1&modificationDate=1635783309769&cacheVersion=1&api=v2)

**Step 3:** After running the script, I have created 5 new wellbores in the Object Tree, all beginning at 3150m MD. I was then able to plan some new legs with the [Target Line](/2.13+Target+Line) tool. Notice that my original well’s GR log data was also retained, but cut back to 3150m MD.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3499327554/image-20211101-162948.png?version=1&modificationDate=1635784191400&cacheVersion=1&api=v2)