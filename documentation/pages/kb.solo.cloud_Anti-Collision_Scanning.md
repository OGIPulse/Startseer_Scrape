# ROGII | Help Resources

Source: https://kb.solo.cloud/Anti-Collision+Scanning

[DrillSpot /](/DrillSpot) [Modes and Module /](/Modes+and+Module) [Directional Drilling](/Directional+Drilling)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Anti-Collision Scanning

In this article, we explain how wellbore collision risks are evaluated and visualized in DrillSpot.

## **Introduction**

Anti-Collision scanning produces Anti-Collision report in real-time to transparently assess collision risks during planning and execution phases.

DrillSpot implements calculations of Center to Center distances and Separation Factors which are aligned with The Industry Steering Committee on Wellbore Survey Accuracy (ISCWSA)clearance scanning rules described in details in a SPE papers1,2.

## **Anti-Collision Calculations:**

![image-20260501-191904.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-191904.png?version=1&modificationDate=1778646610742&cacheVersion=1&api=v2&width=676&height=203)

* Terminology

Center to Center (*C2C*) distance — distance between the reference well at a particular measured depth and an offset well, computed per *Scan method*.

Positional uncertainty of active and offset well (*UR**active well*, *UR**offset well*) — projection of each well's ellipsoid of uncertainty onto the *C2C* direction at the point of interest, computed via the *Error Surface method*.

Scan method — mathematical method used for *C2C* distance calculation. In DrillSpot Anti-collision engine the 3D Least Distance (3 Closest Approach) method is implemented. It returns the shortest distance between the active well, at a particular measured depth, and an offset well. The vector always intersects the offset well at right angles

![image-20260501-192229.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-192229.png?version=1&modificationDate=1778646610775&cacheVersion=1&api=v2&width=250&height=380)

Error Surface method — mathematical method used for *UR**active well*, *UR**offset well* calculation. In DrillSpot Anti-collision engine Pedal Curve method is in use. Radius of uncertainty calculated as a radius of pedal curve on the line joining the points of interest on the reference and offset well.

Separation Factor (*SF*) — ratio defined as center to center distance divided by the combined position uncertainty of the active and offset wells. In DrillSpot *SF* is calculated in accordance with SPE-184730-MS1 formula:

![image-20260513-082123.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260513-082123.png?version=1&modificationDate=1778660486826&cacheVersion=1&api=v2&width=208&height=59)

where *R**r* — Hole radius of the active well, *R**o* — Hole radius of the offset well (review </wiki/spaces/RTM/pages/5573804033> for more details);   
*S**m* — Surface margin term (review </wiki/spaces/RTM/pages/5573804033>for more details);

*k* — Confidence level, the dimensionless scalling factor that determines the probability of well collision (review </wiki/spaces/RTM/pages/5573804033>for more details);

*σ**PA* *—* Projection Ahead uncertainty at 1 standard deviation, the additional uncertainty for well for drilled but unsurveyed hole due to bit to sensor distance and projection ahead of the bit (review </wiki/spaces/RTM/pages/5573804033>for more details);

*σ**s*— Relative uncertainty at 1 standard deviation between the two points of interest derived from their respective positional uncertainties *UR**active well* and *UR**offset well* .

## **Anti-Collision Scanning in DrillSpot**

**Anti-Collision Scanning initiates if the following requirements are met:**

* For the active (reference) well’s and offset wells'</wiki/spaces/RTM/pages/5087690765> and they have EoU calculated
* Offset wells are selected for Anti-Collision scanning. Click on the checkbox beside each well or well plan to select it as an offset. Selecting an object in the object explorer also selects everything in the levels below it.

![image-20260501-164059.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-164059.png?version=1&modificationDate=1778646610797&cacheVersion=1&api=v2&width=654&height=442)

Offset list is generated on global project level though it is possible to select/deselect offset well from the list if they are available in this virtual project. Moreover, anti-collision offsets that are not added to virtual project still will be considered for anti-collision risk zone calculation (well info won’t be disclosed though)

![image-20260501-165501.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-165501.png?version=1&modificationDate=1778646610818&cacheVersion=1&api=v2&width=374&height=356)

* Once all requirements are met Anti-Collision report will populate under active well:

![image-20260501-164331.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-164331.png?version=1&modificationDate=1778646610837&cacheVersion=1&api=v2&width=760&height=391)

## Anti-Collision Settings:

For any global project it is possible to customize anti-collision analysis parameters and anti collision rules

![image-20260501-171033.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-171033.png?version=1&modificationDate=1778646610858&cacheVersion=1&api=v2&width=760&height=498)

### Confidence Level

Confidence level for AC scan — this is the number of standard deviations with which SF is calculated.

Confidence level for EoU evaluation — this is the number of standard deviations with which the survey errors are displayed.

Both values represent a level of probability. The below table represents the confidence levels for one, two- and three-dimensional Gaussian distribution with equal standard deviations in all directions4:

| Probability | Standard Deviations | | | | |
| --- | --- | --- | --- | --- | --- |
| dimensions | ±1 | ±2 | ±2.58 | ±2.79 | ±3 |
| 1 | 68.27% | 95.45% | 99.01% | 99.47% | 99.73% |
| 2 | 39.35% | 86.47% | 96.41% | 97.96% | 98.89% |
| 3 | 19.87% | 73.85% | 91.63% | 94.93% | 97.07% |

Default values are 3.5 for for AC scan confidence level as per SPE WPTS recommendations and 2.79 for EoU dimensions evaluation confidence level.

### Surface Margin

Surface margin term increases the effective radius of the offset well. It accommodates small, undefined errors and ensures that the separation rule will prohibit the activity before nominal contact between the wells, even if the position uncertainty is zero.

Default value is 0.3 m as per SPE WPTS recommendations.

### Project Ahead Uncertainty

Project Ahead Uncertainty is a distance-unit value that defines the positional uncertainty of the projection from the last survey station to the bit, and onward projection along the well plan / target line at 1 standard deviation. In practice, the value depends on the projection length, the planned DLS, and the behavior of the bottom-hole assembly (BHA) in the wellbore. This approximation is oriented primarily normal to the reference well and is mathematically defined as the radius of a sphere.

Default value is 0.5 m as per SPE WPTS recommendations.

### Include Hole Dimensions

Include Hole Dimensions parameter controls how the reference and offset wellbore diameters factor into the Separation Factor calculation. Select an option from the dropdown:

* Subtract OH/OH — subtracts the open-hole diameters of the active (*R**r*) and offset well (*R**o*) sections from the C2C distance. For both wells the value is taken from the section that contains the point-of-interest MD.
* Subtract OH/C — subtracts the open-hole diameter of the active (*R**r*) well section and the casing outer diameter of the offset well (*R**o*) from the C2C distance. For both wells the value is taken from the section that contains the point-of-interest MD.
* Add OH/OH— adds the open-hole diameters of the active (*R**r*) and offset well (*R**o*) sections to the combined error term in the denominator. For both wells the value is taken from the section that contains the point-of-interest MD. The SF formula in this case is:

![image-20260513-043451.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260513-043451.png?version=1&modificationDate=1778646896285&cacheVersion=1&api=v2&width=230&height=59)

* Add OH/C — adds the open-hole diameter of the active well (*R**r*) section and the casing outer diameter of the offset well (*R**o*) section to the combined error term in the denominator. For both wells the value is taken from the section that contains the point-of-interest MD. The SF formula in this case is the same as in the previous option:

![image-20260513-081626.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260513-081626.png?version=1&modificationDate=1778660191581&cacheVersion=1&api=v2&width=230&height=59)

* None —Hole dimensions ignored for both active and offset well.

![image-20260513-081709.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260513-081709.png?version=1&modificationDate=1778660233347&cacheVersion=1&api=v2&width=149&height=59)

In case if Casings and Hole Sections are not defined for a well Through Borehole Diameter value (*TBD*) will be taken instead.

Default option is `Subtract OH/OH` as per SPE WPTS recommendations.

### Anti-Collision Rules

Anti-Collision Rules define what counts as dangerous proximity between active and offset wells — the conditions under which point of interest at a given MD on the reference well is assigned a risk level in the Anti-Collision report. By risk level, rules are split into:

* Alert Zone
* Minor Risk Zone
* Major Risk Zone

By condition type, rules are split into:

* **SF Rule** — rule based on the SF value threshold, with SFAlert > SFMinor > SFMajor. When the actual SF falls below a threshold, the corresponding risk level is assigned.
* **Min C2C Rule** — rule based on fixed threshold for the C2C value, with C2CAlert > C2CMinor > C2CMajor. When the actual C2C falls below a threshold, the corresponding risk level is assigned.
* **Depth Ratio Rule** — rule based on depth-proportional C2C threshold. *Threshold* = *depth coefficient × MD* at the point of interest, optionally capped at a maximum distance. When the actual C2C falls below a threshold, the corresponding risk level is assigned.
* **Surface Rule** — rule based on C2C threshold based on wellhead distance designed to avoid shallow depth collisions when uncertainty values are extremally small compare to C2C distances and Hole dimensions.

  *Threshold =* *N% × (C2C − R**r* *− R**o*), capped at L.

It is forbidden to set up rules with identical threshold values so no two conditions of the same type may be assigned the same risk level. Only one Depth Ratio Rule and one Surface Rule can be configured; both are always set to Major Risk.

Anti-Collision rules by default set up as:

SF Rule - Alert - 5  
SF Rule - Minor - 1.5  
SF Rule - Major - 1  
Surface rule - 80% or 10m

## **Implementation Validation**

To ensure correct implementation validation was performed according to the ISCWSA recommendations. For validation of the clearance evaluation calculation, [ISCWSA has published Standard Set of Wellpaths](https://www.iscwsa.net/articles/standard-wellpath-revision-4-word/) dataset with 11 collision scenarios.

Agreement with the results is expected to be within one decimal place for values less than 10. DrillSpot Anti-Collision scanning implementation was successfully verified by comparing calculated C2C and SF versus reference values from ISCWSA dataset.

![image-20260501-173759.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-173759.png?version=1&modificationDate=1778646610891&cacheVersion=1&api=v2&width=760&height=452)![image-20260501-173817.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-173817.png?version=1&modificationDate=1778646610915&cacheVersion=1&api=v2&width=760&height=453)![image-20260501-173826.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-173826.png?version=1&modificationDate=1778646610936&cacheVersion=1&api=v2&width=760&height=452)![image-20260501-173835.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-173835.png?version=1&modificationDate=1778646610957&cacheVersion=1&api=v2&width=760&height=453)![image-20260501-173844.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-173844.png?version=1&modificationDate=1778646610979&cacheVersion=1&api=v2&width=760&height=452)![image-20260501-173853.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-173853.png?version=1&modificationDate=1778646611001&cacheVersion=1&api=v2&width=760&height=453)![image-20260501-173904.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-173904.png?version=1&modificationDate=1778646611025&cacheVersion=1&api=v2&width=760&height=452)![image-20260501-173911.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-173911.png?version=1&modificationDate=1778646611046&cacheVersion=1&api=v2&width=760&height=453)![image-20260501-173921.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-173921.png?version=1&modificationDate=1778646611067&cacheVersion=1&api=v2&width=760&height=452)![image-20260501-173928.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5934776467/image-20260501-173928.png?version=1&modificationDate=1778646611088&cacheVersion=1&api=v2&width=760&height=452)

\*Well 10 case with sidetrack is under development.

## **Acknowledgements**

1. Sawaryn S. J., 2017. Well Collision Avoidance Management and Principles. SPE-184730-MS.<https://onepetro.org/SPEDC/proceedings-abstract/17DC/17DC/D021S007R001/194574?redirectedFrom=PDF>
2. Sawaryn, S.J., Wilson, H., Bang, J., et al. (2019). Well-Collision-Avoidance Separation Rule. SPE-187073-PA. <https://onepetro.org/DC/article/34/01/01/206699/Well-Collision-Avoidance-Separation-Rule>
3. ISCWSA, 2013. Collision Avoidance Calculations - Current Common Practice <https://www.iscwsa.net/media/files/files/b6fb074d/current-common-practice-in-collision-avoidance-calculations-oct-2017.pdf>
4. ISCWSA, 2017. Standard Set of Wellpaths for Evaluating Clearance Scenarios <https://www.iscwsa.net/articles/standard-wellpath-revision-4-word/>
5. ISCWSA, 2017. Collision Avoidance Lexicon. <https://www.iscwsa.net/media/files/files/4cadb6d7/collision-avoidance-lexicon-2017-english.pdf>