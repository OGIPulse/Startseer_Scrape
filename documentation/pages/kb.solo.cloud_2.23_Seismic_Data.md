# ROGII | Help Resources

Source: https://kb.solo.cloud/2.23+Seismic+Data

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [2. Objects](/2.+Objects)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

2.23 Seismic Data

# **Seismic Overview**

StarSteer now has the ability to incorporate depth converted SEGY seismic volumes via our Solo Cloud environment. The entire seismic volume is stored in the Cloud projects while specific slices are brought into wells in StarSteer and displayed in the background in a manner similar to imported XYZ grids.   
  
**Display Options:** The Seismic volume can be displayed in the [Geosteering Cross-section](http://starsteer.atlassian.net/wiki/spaces/SS/pages/348028978/1.2+Windows#id-1.2Windows-GeosteeringWindow).

There is no longer a limit on the size of the SEGY file you are looking to import. Go big!

StarSteer only accepts seismic volumes which are in IBM format.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3796140080/seismic%20overview.png?version=2&modificationDate=1659107694285&cacheVersion=1&api=v2&width=442&height=246)

---

# **Displaying Seismic**

Seismic Volumes are located in the object tree. Simply check or uncheck the box to display the Seismic file or turn it off.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3796140080/image-20221115-233317.png?version=1&modificationDate=1668555199406&cacheVersion=1&api=v2&width=261&height=219)

---

# **Seismic Data Display and Formatting**

Like everything else in StarSteer’s Object Tree, the seismic volumes have a designated format tab from which all the display functionality for seismic volumes may be controlled.

1. Just like regular XYZ grids, you have the option to display the seismic slice based on the VS Azimuth plane, or the active well’s trajectory (survey) data. The same options for grids are also available for choosing to slice along your well plan or actual well (see [Well Format](/2.1+Wells)).
2. The Palette section, including log scale, empowers users to fine-tune the color fill and gain settings for the seismic volume. The palette drop arrow offers a wide range of color palette options, including those found in the Log Format section, while also introducing the innovative [custom color palette editor](#). Users have the flexibility to manually adjust the minimum and maximum limits in order to further refine the visualization
3. The Fill Editing section allows for control of the lightness and transparence of the seismic color fill via two slider bars.
4. The statistics section contains the raw seismic volume XYZ and inline/crossline information that is currently being displayed.

**Dynamic slice.** Seismic is sliced along any extension (to a target line or to a well plan). When editing the target line in map view, you’ll see how the seismic is reprojected along the extension.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3796140080/Seismic%20Format%20Ribbon.png?version=1&modificationDate=1684513501071&cacheVersion=1&api=v2&width=680&height=155)

# **Importing Seismic Data**

Importing depth converted seismic volumes follows the same drag/drop methodology as most other data types in StarSteer. Please do remember that seismic data may only be added to Solo Cloud projects and not locally saved StarSteer projects.

1. Locate your depth converted SEGY file and drag/drop it onto the “Seismic” heading in the StarSteer object tree.
2. **The Import** window now **automatically sets the proper bytes** for X, Y, Z, Inlines and Cross-lines headers. You can also preview the SEGY file header info.

Once the data is loaded, simply turn on the check box next to the seismic volume and the relevant seismic slice will appear as a backdrop to the active lateral well.

Turn on **Seismic in Map view** to see its **boundary**.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3796140080/seismic%20import.png?version=3&modificationDate=1659107765136&cacheVersion=1&api=v2&width=680&height=236)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3796140080/image-20230103-193332.png?version=1&modificationDate=1672774415728&cacheVersion=1&api=v2&width=868&height=732)

---

# **Seismic Z-Shift**

Z-shift option facilitates shifting the entire cube if imported without accurate datum.

1. Object Tree: Seismic file is selected
2. Operation Tab
3. Input Area: Enter Shift Value and Hit Run

Z-Shift changes will affect all users in Solo

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3796140080/ZshiftEdited.jpg?version=1&modificationDate=1697224223668&cacheVersion=1&api=v2&width=882&height=458)