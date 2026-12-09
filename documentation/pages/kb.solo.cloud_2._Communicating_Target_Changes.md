# ROGII | Help Resources

Source: https://kb.solo.cloud/2.+Communicating+Target+Changes

[StarSteer /](/StarSteer) [Best Geosteering Practices /](/Best+Geosteering+Practices) [Geosteering Articles](/Geosteering+Articles)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

2. Communicating Target Changes

# **Introduction:**

There are three main methods for defining the desired path of a lateral wellbore during drilling: Target Inclination, 0' VS Target Line, and Target Waypoints.  StarSteer's [target line too](/2.13+Target+Line)l allows for easy visualization and communication of target changes using all three methods. The targets can be placed visually with a mouse or by entering specific values, and can be constrained with a specific dogleg severity angle (DLS). Once the target line has placed, the target's intended location can be communicated by using the values generated in the the target line spreadsheet,or a survey an be created with MD, Inclination and azimuth values.

# **Target Lines in StarSteer**

The process of creating and editing a target line is detailed in [Section 2.13](/2.13+Target+Line).

# **When to use the Target Line?**

The target line can be used for a number of different scenarios, the most common of which are

* Evaluating land point changes (see also, [1. Approaches to Landing a Well in StarSteer](/1.+Approaches+to+Landing+a+Well+in+StarSteer))
* Communicating changes to the lateral trajectory

---

# **Using the Target Line to Evaluate Land Point Changes.**

The [target line tool](/2.13+Target+Line), using its "extend trajectory" functionality, allows for on-the-fly evaluation of your target land point (as well as changes to it) at the touch of a button.  In the example below, the planned land point is projected to land within the reservoir, but will likely end up below the ideal target zone.  We'll pretend that the drilling engineer has told us that he does not want to exceed a dog leg severity of 9 deg/100'.  The target line has been set with the blue dot at its base representing the target land point and the line pointing in the desired drill-out inclination.  The hashed "extend trajectory" line will project a theoretical well plan from the last survey point to the beginning of the target line (blue dot).  If you have imposed a DLS limitation (9 deg/100' in this case), then the software will not allow the projected well path to exceed that limitation.  This feature allows the user to quickly evaluate potential land point changes against drilling limitations right there in StarSteer.

In Illustration A, the projected land point is projecting below where we expect the target zone to be.  Illustration B shows the highest we can raise the land point and without violating our DLS restriction.  Illustration C shows a land point change that can't be achieved under the current restrictions (note how the trajectory line doesn't meet the blue dot representing the beginning of the target line).  In this case, we'd have to land low and drill up into zone.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1404469249/landing%20low.png?version=3&modificationDate=1560884429793&cacheVersion=1&api=v2&width=407&height=250)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1404469249/mid%20landing.png?version=2&modificationDate=1560884436295&cacheVersion=1&api=v2&width=408&height=250)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1404469249/can%27t%20reach%20LP.png?version=4&modificationDate=1560884565854&cacheVersion=1&api=v2&width=394&height=250)

---

# **Communicating Alterations to the Well Plan**

As with most technical endeavors, effective communication is critical to ensuring the effective cooperation of multi-disciplinary teams toward success.  From a geosteering perspective, this means being able to effectively communicate when the geological interpretation suggests that a change in the well plan is required in order to keep the well bore within the desired target zone and away from hazardous formations.  As mentioned in the introduction of this article, the three main methods for defining a well plan within the lateral are a Target Inclination, a 0' VS Target Line, and a series of Target Points defined by 'VS and 'TVD.  Each of these methods can accurately define the desired path forward for the well bore.  In the end, selection of one method over the other often boils down to personal preference and understanding the relative strengths/weaknesses of each method (these can frequently be specific to individual geologists, drillers, and engineers as well as geological formations).