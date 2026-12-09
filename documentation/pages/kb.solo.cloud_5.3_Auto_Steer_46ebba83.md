# ROGII | Help Resources

Source: https://kb.solo.cloud/5.3+Auto+Steer?updated_at=1735920092333

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [5. Modes & Modules](/5.+Modes+Modules)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

5.3 Auto Steer

# **Introduction**

**Auto Steer**(formerly known as Assisted Geosteering) gives your StarSteer a boost with Rogii’s **Auto Steer** and [**Auto Tops** technology](/5.7+Correlation+Panel#Auto Tops). Auto Steer allows users to use Assisted Geosteering and the Geosteering Spectrum to further constrain the best interpretation for each well, while Auto Tops makes it quick and easy to pick tops in your correlation panel. Auto Steer can be used as an auto-pilot when away from the desk (connect to WITSML for data stream), to run an alternate interpretation as a second opinion, or to quickly do a resteer on an existing well. The Geosteering Spectrum gives the user a statistical "geosteering space solution" of all possible geosteering interpretations.

For more information or to be set up with Auto Steer, please contact your account rep or northamerica@rogii.com

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1452343359/image2023-8-1_15-33-8.png?version=1&modificationDate=1690921987773&cacheVersion=1&api=v2)

---

# **Auto Steer (Assisted Geosteering Mode)**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1452343359/image2023-8-1_15-34-44.png?version=1&modificationDate=1690922083723&cacheVersion=1&api=v2)

The Auto Geosteering feature is a specific "[Mode](/5.+Modes+Modules)" in StarSteer just like [Geosteering](/5.2+Geosteering), [Mapping](/5.6+Mapping), or [Typewell Referencing](/5.1+Typewell+Referencing).  It has its own, unique toolbar where the Assisted Geosteering functionality resides.  Switching between modes happens seamlessly without interfering with Assisted Geosteering operation.

Typewell Referencing

 

Prior to using Auto Steer, the user must perform the [Typewell Referencing](/5.1+Typewell+Referencing) process.

---

# **Auto Steer - Single Well**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1452343359/image2023-1-11_11-7-41.png?version=1&modificationDate=1673460462259&cacheVersion=1&api=v2&width=900&height=96)

The **Autocorrelation** section of the toolbar is where the settings that control the Assisted Geosteering functionality live.

****Start:****Begins the autocorrelation. When Auto Steer is running, a lightning bolt icon will appear in the object tree on the active interpretation. Once started, the autocorrelation runs and will remain on while waiting for new data. Once new data is added either manually or through WITSML, it will interpret the new dataset automatically. **Log:**Select the log from the lateral well to be used  
**Typelog:** Select the log from the typewell to be used  
**Horizon smoothness:** Ranges from 0.1 - 3.0. Determines the amount of dip change that can occur from one segment to the next. A lower coefficient creates a more rugged interpretation. A higher coefficient creates a smoother interpretation.  
**Set tops:**When selected, allows users to select a Topset from a Typewell that they wish to correlate against. Once a user clicks start, the AG module will run and tops will be automatically picked. After it's done, users will notice a new Topset in their lateral interpretation with the same name as the Topset from the Typewell. The tops will have been autocorrelated by the Assisted Geosteering.   
**AS start:** Set the MD at which the Auto Steer starts running. Either type a value or click the pencil tool to interactively set the MD start in the cross-section or vertical track. When adjusting the autocorrelation interpretation manually, set the AS start at a greater MD than where the change occurred, and the user change will be honored.  
**Regional dip:** Manually set the average regional dip or click on the arrow to toggle to Grid slice.  
![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1452343359/image2023-6-12_10-44-51.png?version=1&modificationDate=1686588291824&cacheVersion=1&api=v2)  
**Dip range:**Select the dip range. Dip range is added and subtracted from regional dip to give the minimum and maximum dip allowed in the autocorrelation.

Did you know... Logs with extraneous data may harm your autocorrelation. Log despiking and averaging filters can be applied to help improve your AutoSteer correlation! Regional dip vs Grid slice will also have a strong effect in some cases.

---

# **Auto Steer - Multi Well**

**![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1452343359/image2023-1-11_11-12-44.png?version=1&modificationDate=1673460765716&cacheVersion=1&api=v2&width=900&height=121)**

To save time, **Auto Steer's Multi Well module** allows you to steer and create interpretations for multiple wells at once. Just press "Start"!

You can choose to run it on just the wells you have displayed or on all wells in the project.  All wells need to have proper surface hole locations, GR logs, and Typewells must have Topsets.

Make sure that the logs include "Gamma" or "GR" somewhere in the log name. This allows the algorithm to identify the correct log to correlate against.

The algorithm will automatically choose the closest typewell to the lateral to steer against within a 5km radius from the nearest part of a horizontal trajectory.

This will result in a new interpretation under each well named "Auto\_Interpretation1", which will have all horizons generated.

---

# **Auto Steer Spectrum**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1452343359/image2020-9-9_16-31-32.png?version=1&modificationDate=1599690693910&cacheVersion=1&api=v2)

The Spectrum feature of Auto Geosteering creates a "Heat Map" along your cross-section designed to represent the range of geosteering possibilities and their relative likelihood for a given horizon.  In the toolbar, you set the horizon you wish to run Spectrum on and define a segment size.  You can then start the Spectrum run and watch as the heat map generates across the cross-section in a matter of minutes.  In the example below, a spectrum heat map was generated for the Cleveland Shale horizon.  You can see what the computer has determined to be the most likely path for that horizon (based on the typelog) highlighted by the coherent red shading running across the cross-section.

Please note that the Auto Steer spectrum calculation is sensitive to the scale that the Cross-section window is displayed in.  
For instance if users have selected VS as their cross-section view, then the Auto Steer spectrum will be calculated according to the VS scale.  
This same logic applies to the TVT (True Vertical Thickness) scale. If selected as the default scale in cross-section, Auto Steer Sprectrum will be calculated according to TVT scale.   
  
\*For this reason we highly recommend renaming any Auto Steer Spectrum that has been created to include the scale with which it was referencing. Ex AG Spectrum - TVT scale.

---

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1452343359/heat%20map.png?version=1&modificationDate=1565811877593&cacheVersion=1&api=v2&width=852&height=400)

---

# **Auto Steer in Action**

Below is a walkthrough describing how to set up your project to successfully run the Auto Steer tool on a given well.  Also included is a video showing an example run.

1. You'll need all the same data required to manually geosteer a well in StarSteer.
   1. [Well trajectory](/2.1+Wells) (survey)
   2. [Log data](/2.5+Logs)
   3. [Typelog](/2.4+Typewell)
   4. [Typelog topset](/2.10+Tops)
2. Go to [Typewell Reference](/5.1+Typewell+Referencing) mode and make sure to correctly link and reference your typelog to the drilling well data.  Make sure to set the interpretation start point.
3. Go to [Auto Geosteering](#id-5.3AutoSteer-AGtoolbar) mode and fill in the fields in the autocorrelation section of the toolbar.
   1. Log (to be used in correlation)
   2. Typelog (log to be correlated against)
   3. Horizon smoothness
   4. AS Start (in MD)
   5. Regional Dip
   6. Dip Range
4. Click the Start button and your AS interpretation should appear on the screen after a brief delay.
5. The AS tool will continue to run after it finishes interpreting the available data in your project and will not turn off until you click the Stop button on the toolbar.  It is effectively waiting for more data to interpret and will automatically "steer" any new data that is added to that particular well.

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1452343359/Untitled Project.mp4)