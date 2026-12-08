# ROGII | Help Resources

Source: https://kb.solo.cloud/7.+Multi-Typewell+Best+Practices

[StarSteer /](/StarSteer) [Best Geosteering Practices /](/Best+Geosteering+Practices) [Geosteering Articles](/Geosteering+Articles)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

7. Multi-Typewell Best Practices

This article will guide users through some of the best practices when using multiple Typewells in StarSteer. In this section we won’t cover how to properly set up your Typewell, however, should you need a refresher you can always click on [Typewell](/4.+Typewell+Referencing) to be taken to our KB with detailed instructions on how to best set up and manage your [Typewells](/4.+Typewell+Referencing).  
  
**Starting from StarSteer 2025.2**:

* Vertical track displays typewells data with their actual thicknesses.
* Lateral data adapts by matching names of typewells tops with active interpretation horizons.

![image-20250827-115525.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3173712023/image-20250827-115525.png?version=1&modificationDate=1756295727383&cacheVersion=1&api=v2&width=800&height=410)

Once you have both Typewell properly set up, the following gives 2 options on how to best manage and geo-steer using multiple Typewells.  
  
1. Dividing the Gamma Ray

2. Using only a single Interpretation

3. Using two Interpretations

# **1. Dividing the Gamma Ray**

1. Copy and paste your gamma ray curve in the object tree so that you have 2 of the same curve.
2. Use the MD range section of the Log Format Tab to define the start and end of each gamma ray. In this example, my GR1 ended at 4,298 and my GR2 started at 4,298.

   1. The gamma ray curves can both be dragged and dropped onto the horizontal track to see a complete lateral log.
   2. This process can be done as many times as needed.
3. In the vertical track, display both typewells that will be used to steer and drag and drop the respective gamma ray curves onto the vertical tracks. Once the gamma rays are in their respective tracks, proceed with geosteering as you would normally.

   1. This only requires a single interpretation.

![Snag_68f7da5.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3173712023/Snag_68f7da5.png?version=1&modificationDate=1713302089697&cacheVersion=1&api=v2&width=678&height=392)

# **2. Using only a single Interpretation**

When approaching geosteering with multiple Typewells and electing to use a single interpretation, the best practices are as follows:   
Set up two vertical tracks and display the logs from Typewell 1 in one track and Typewell 2 in the other track. When you see that the Hz gamma is more closely matching Typewell 2, simply focus your attention on the track with Typewell2 logs and steer in there.   
  
To **duplicate** your Hz Gamma so that it is in both tracks, drag the gamma from the object tree and **hold the CTRL key** before dropping it into the additional vertical track.

**Drawbacks** to this method are that the horizons might not be lined up very well for the second Typewell and you do not have a record of where you switched between Typewells. But it is the easier method

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3173712023/image-20210607-164102.png?version=1&modificationDate=1623084066517&cacheVersion=1&api=v2&width=340&height=597)

# **3. Using two Interpretations**

When approaching geosteering with multiple Typewells and electing to use two interpretations, the best practices are as follows:

1. Create a copy of your first interpretation when you reach the end of needing Typewell 1. Leave the remaining gamma as one large segment but grey it out (by clicking on the segment bar at the bottom of the horizontal track). Then go to the Interpretation Format tab and uncheck “Display Hidden Segments…”
2. Go into Interpretation2, delete the horizons within this interpretation, and create new horizons from Typewell 2 (make Interpretation2 **active** before doing this! that will ensure the horizons are created in Interp2).
3. Hide/grey out all the segments in Interp2 which were done using the first Typewell. As before go to the Interpretation Format tab for Interp2 and uncheck the same box.
4. Now you can turn on Typewell 2 gamma and turn off Typewell 1 gamma, Leave both interpretations on but have **Interp2 active**. Steer as normal.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3173712023/image-20210607-171017.png?version=1&modificationDate=1623085821178&cacheVersion=1&api=v2&width=1002&height=418)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3173712023/image-20210607-172156.png?version=1&modificationDate=1623086519506&cacheVersion=1&api=v2&width=680&height=100)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3173712023/image-20210607-173418.png?version=1&modificationDate=1623087261605&cacheVersion=1&api=v2&width=1838&height=857)