# ROGII | Help Resources

Source: https://kb.solo.cloud/6.+Deviated+or+Horizontal+Typewells

[StarSteer /](/StarSteer) [Best Geosteering Practices /](/Best+Geosteering+Practices) [Geosteering Articles](/Geosteering+Articles)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

6. Deviated or Horizontal Typewells

Any wells loaded in as a typewell needs to be vertical well, or a converted TVD log if deviated or horizontal. Trying to steer against a non-TVD log can result in incorrect interpretations and calculated dips due to skewed thicknesses.

---

The first step in this regard is to, when possible, ensure that trajectory data is loaded for your typewells. This has the effect of converting your MD logs to TVD logs. Optionally some users will simply export a TVD based log to use as their Typewell. This works well as long as the apparent bed dip is relatively flat. The more that dip varies from 90° in a formation the more that the formation will appear thicker or thinner than it is in actuality. StarSteer also has a function called a Pseudo Typelog which allows a user to generate a vertical log which takes both dip and TVD into account. This is a very popular feature when we want to use a previous lateral to steer the next lateral on the pad.

If you have a deviated or lateral well which you would like to use as  a typewell, either import the TVD log (if you have it) into the typewell, or create one in StarSteer. The process of creating a TVD log is straight forward, and is described in [Section 6.1](/6.1+Pseudo+Typewell)