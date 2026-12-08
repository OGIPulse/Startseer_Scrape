# ROGII | Help Resources

Source: https://kb.solo.cloud/2.+Correcting+for+large+bed+dip+on+a+deviated+typewell

[StarSteer /](/StarSteer) [Best Geosteering Practices /](/Best+Geosteering+Practices) [Pre-Drill Articles](/Pre-Drill+Articles)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

2. Correcting for large bed dip on a deviated typewell

**Introduction:**

In most geosteering scenarios we correlate our active horizontal well to an offset vertical (or near vertical) well nearby. Our average formation dip ranges from 0-5 degrees. In these cases, we assume that the slight deviation of a vertical typewell doesn't dramatically change the true vertical thickness (TVT) of the formation. Even if your typewell has a good amount of deviation from vertical, you can load the typewell's survey and StarSteer will incorporate this data when displaying the logs in TVT. The issue arrises when you use a highly deviated typewell that cuts through a highly dipping formation (see image on right). The issue we run into here is that the resulting TVT of the recorded log will either be much greater or much smaller then the actual TVT. Within StarSteer, there is a method that allows you to correct the resulting log for the bed dip. Below you will find the steps to complete this workflow.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1078231041/Diagram.png?version=2&modificationDate=1547065930884&cacheVersion=1&api=v2&width=390&height=309)

**Workflow Overview:**

1. [Load Typewell as a lateral well](/3.3+Typewell)
2. [Create Interpretation](/2.3+Interpretation)
3. [Set regional bed dip](/2.3+Interpretation)
4. [Create pseudo-typelog](/6.1+Pseudo+Typewell)

******************Step 1: Load typewell as a lateral******************

As we will be correcting for a bed dip by stretching or squeezing the typelog data we need to first load the well as a lateral. This workflow cannot be done when you load the typewell regularly as a "typewell". As of now, this is the only workflow that will require this procedure. We recommend deleting the typewell (loaded as a lateral) once this process is done to avoid any confusion further down the road. To load the typewell make sure you have both the surveys and the logs. Click here for [lateral well import](/3.1+Lateral) or [lateral log import](/3.4+Logs) workflow

******************Step 2: Create Interpretation******************

Next, the "typewell" essentially needs to be geosteered in order to stretch or squeeze the log data. To do this, simply enter the ["Geosteering Mode"](/5.2+Geosteering). You should now see an "Interpretation 1" under the well in the object tree that has 1 segment.

******************Step 3: Set regional bed dips******************

To account for the steeply dipping beds we need to assign a bed dip to our interpretation from above. This bed dip value will come from the regional geologic knowledge of the formation (seismic, structure grids etc.). Remember, the bed dip in geosteering mode is calculated based on the vertical section azimuth and thus will always be an apparent dip unless the vertical section azimuth is set to the dip direction azimuth of the formation. If you would like to use the true formation dip, simply set the VS azimuth to the dip direction azimuth. The easiest way to assign the dip is to open up the [interpretation spreadsheet](/2.3+Interpretation#InterpretationSpreadsheet) and for the one segment present, manually type in the dip value. Once the dip has been assigned, the log signature will change in TVT scale to the correct one.

******************Step 4: Create pseudo-typelog******************

Lastly, we will need to convert this well from a lateral well back to a typewell for geosteering/correlation purposes. Please follow the [procedure of creating a pseudo-typelog](/6.1+Pseudo+Typewell).

To display the typewell in the cross-section, make sure to load "fake" vertical survey into it. If you load the original survey into the pseudo-typewell created above then the logs will be calculated wrong and not displayed correctly.