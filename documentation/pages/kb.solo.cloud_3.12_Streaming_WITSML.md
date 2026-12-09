# ROGII | Help Resources

Source: https://kb.solo.cloud/3.12+Streaming+WITSML

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [3. Data Import](/3.+Data+Import)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

3.12 Streaming WITSML

# **WITSML Overview**

**WITSML** is an acronym for *Wellsite Information Transfer Standard Markup Language*. It is a standard for transmitting wellsite data from the rig to different stakeholders involved in the well placement process (ex. drilling contractors, service companies, O&G companies etc.). It allows users to geosteer in real-time, as WITSML live-streams trajectories, logs (containing text values will be streamed as Comments in StarSteer), mudlogs, etc from the drilling rig into StarSteer. WITSML enhances decision-making in the geosteering process.

StarSteer supports all major WITSML providers, including but not limited to:

* Schlumberger
* Baker Hughes
* Halliburton
* Pason
* Petrolink
* Digidrill
* National Oilwell Varco (MD Totco)
* Kongsberg
* Polaris Guidance
* Petroviser

WITSML server path is remembered by project. Pay special attention when using WITSML when operating multiple rigs.  
  
If your service provider is a local provider with settings different from standard WITSML please contact [support@rogii.com](mailto:support@rogii.com) to help you to set up WITSML connection stream.

  

---

# **WITSML: Connecting to Server**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/716800188/server%20window.png?version=1&modificationDate=1659461728874&cacheVersion=1&api=v2&width=770&height=407)

********Step 1******:** Ensure the appropriate lateral is activated (Double click on the lateral name or right click on the lateral and 'Set Active').

********Step 2******:** Click Data > Server and Data.

********Step 3******:** Enter the Server address, Login, Password and click Connect.   
**Optional:** Select the Pre-Auth box for StarSteer to remember your login credentials and pre-authenticate each time you connect to the WITSML server. 

If you are unable to connect please verify with your WITSML service provider the link and your credentials.

********Step 4******:** Define if you would like to [Replace, Merge, or Append](#id-3.12StreamingWITSML-Datainputmethod) data **the data.**

Independent streaming

 

In StarSteer 2022.2 and newer you can choose the streaming method independently for trajectories, logs (incl. image logs) and mudlogs.

**********Step 5******:**** Select Well, trajectory and logs that you would like to stream real-time. Users can search for their specific well and log(s) by entering the well name and log within the Filter tabs for a quick and easy WITSML search or by manually searching through the populated drop-down menu once connected to the WITSML server. 

********Step 6******:** Select "Query every" if you would like to automatically connect to the server every X minutes.

********Step 7******:** Click "Start Streaming".

Once a WITSML connection has been established, Starsteer will remember/ recall the WITSML data after initially being setup.   
To change between streams or change connection information a user would have to reselect the WITSML data they wish to stream.

Update: Now the WITSML indicator displays the intervals of streamed data in Measured Depth

# **Replace, Merge, or Append data**

---

# **WITSML: Common errors**

---

# Streaming Mudlogs in WITSML

Mudlog objects can be streamed in through WITSML by following the setup steps from above. Users can select mudlog objects in the same way that they select trajectory and log objects. Once connected, mudlog data will stream in automatically.  
  
A new [comments object](/2.12+Comment+Box) called 'interpreted' will also be streamed. This allows users to automatically push their lithology descriptions at the same time.The 'interpreted' comment box can be toggled on and off to reveal sample descriptions when needed.

Users can choose to stream geological descriptions, lithology percentages, or both!

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/716800188/mudlog%20full.png?version=1&modificationDate=1649708531296&cacheVersion=1&api=v2&width=878&height=400)

Comments toggled on and comments spreadsheet open (the highlighted box shows hidden comments along the wellbore):

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/716800188/hidden%20comments.png?version=1&modificationDate=1659030080163&cacheVersion=1&api=v2&width=878&height=455)