# ROGII | Help Resources

Source: https://kb.solo.cloud/StarSteer+What+s+new

![StarSteer-logo-black.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4764106762/StarSteer-logo-black.png?version=1&modificationDate=1729524720800&cacheVersion=1&api=v2&width=146&height=28)

Download StarSteer 27:

* [Activation code](https://software.rogii.com/starsteer/StarSteer.zip)
* [Flexnet](https://software.rogii.com/starsteer/StarSteer.FlexNet.zip)

# New Release: StarSteer 27

Watch the [Headline Features video](https://youtu.be/h4fBKmmqySU?si=RWiKYPL0ixxrlUyC) (2min)

Curious about What’s changed? [Watch the video](https://youtu.be/mVGQnvAVgxQ?si=J01C9DYRKMWnJ0eZ) (2min)

# **October 2026**

Bug fixes - StarSteer 2027.0.31 and 2027.0.32

# September 2026

### **Redesigned StarSteer.** The interface has been rebuilt around the window you are working in.

* [**A bottom toolbar in every window**](/1.3.7+Tools+Ribbon#As-of-StarSteer-version-2027.0%2C-the-Tools-Ribbon-has-been-slightly-modified.) - holding that window's own scene tools, editing tools and mode switches.
* [**Scale bars redrawn**](/1.2+Windows#Geosteering-Window%5BinlineExtension%5D) - the grey axis strips are gone and the values now float over the scene.
* **Quick Look table -** replaces the status bar - readouts now appear in the view itself, and in Geosteering they became part of the table widget.

### **Well Attributes, end to end.** The Well Attributes introduced in 2026.1 now reach every part of StarSteer

* [**Pie charts**](/1.2+Windows#New-to-2027.0) **-** show attribute values on wells in Map View.
* [**Filters**](/1.1+Object+Tree#Object-Filters) - narrow your trees by attribute value, down to the wells you need.
* [**Color by**](/1.2+Windows#New-to-2027.0) - paints the wells in Map View by any attribute value.
* [**Identifier attributes**](/1.1.1+Group+Tree#Well-Attributes) - are a new type whose values must be unique across the project.
* [**Well labels**](/2.1+Wells#Displaying-Wells) - in the Object Tree can now come from any attribute value.
* **[Python, calculated log](https://kb.solo.cloud/2.5+Logs) formulas and geosteering reports** - now work with well attributes.

### [**Map View**](/1.2+Windows#New-to-2027.0)

* Show and edit **Images and Comments** in Map View.
* **Grids isolines** adapt to the zoom: the right number of lines and labels at every scale, smoothed so they no longer look angular.
* Use the **lasso to edit Sticks** in bulk - press the left mouse button and drag,  the separate lasso tool is gone.
* **Display Trajectory corridors** in Map View.
* **Map underlay** - better-looking tiles, and a **Blank Layer** that shows your Solo Data Factory data without a Google basemap behind it.
* Push a saved Map View to **StarLite.**

### **[3D View](https://kb.solo.cloud/1.2+Windows)** is rebuilt on a new rendering engine.

* Full **multi-window** support.
* **Show** **object labels** and **isolines** on grids.
* More object types will follow in the next releases.

### **Correlation Panel**

* **Move tracks** - Drag tracks into a new order in the Correlation Panel and the Geosteering window. Hold Shift while dragging or resizing to apply the change to every displayed well at once, or use the "to all wells" icon to add, remove or reconfigure tracks across all wells in one click.
* **Consistent top names** - right-click to pick a top name already in the project.
* **Undo/Redo** - now covers Well Correlation edits.
* **Long names in headers** - hover a truncated well or object name to see it in full.
* **Correlation line color** - tell your lines apart in Map View.
* **Ghost -** now has a shortcut - H.

### **Geosteering**

* **AI Geosteering** is not Automated Geosteering with a new engine - it is a new product built on computer vision technology. Talk to your Account Executive to get on it.
* **Polygons as stripes** - an area-only polygon becomes a colored band on the Cross Section, bounded where the trajectory crosses in and out.
* **Vertical tracks per interpretation** - your logs stay where you put them.
* **Several views per well in StarLite** - name the tab you are pushing into and each view keeps its place.
* **Right-click in the view** - the context menu you know from the tree, now in Geosteering and Slice View too.

### **[Polygon Attributes](https://kb.solo.cloud/2.17+Polygons).** Every polyline carries your own attributes.

* **Show their values** in Map View and Slice View, and drive Mapping Mode with the numeric ones.
* **[Shapefile import rebuilt](https://kb.solo.cloud/3.10+Polygons)** - attributes come in with the polygons, and lat/long files are reprojected into the project's coordinate system.

### **Object formats**

* **[Global Object Styles](https://kb.solo.cloud/1.1.2+Template+Library)**- give the project a single library of formats you can look through and tune, and every new object is created from it.
* **Custom Formats** keep spreading - **Map View** is now free to style its objects independently of every other window and every other user.
* **Copy/Paste Style** works for every object type and can be pasted onto a selection of objects, a folder, a Well List or a Log Family in one action.

### **Object and Group Trees**

* **Convert Wells to Typewells and back** by dragging between categories.
* **Move objects between wells** and tops between topsets by drag or copy**.**
* **Mass actions in the trees** - select as many objects as you like and star, link, export or copy them in one go.
* **Folders** now take New and Import directly, turn into Well Lists, and can be copied whole.
* **The hide empty folders filter** - clears folders with nothing in them out of the tree.
* **Sticky parents** - scrolling into a deep branch keeps its well, folder and category pinned at the top of the tree.
* The Object Tree no longer fills up with branches you did not open yourself.

### **Solo**

* **[Get Window](https://kb.solo.cloud/1.3.2+Window+Tab)** now spans the whole project family - global and virtual projects in one list.
* **Shared inversion parameters** - Multi-Layer Inversion settings and status live on Solo, so everyone sees the same inversions, knows which are still running, and can pick one up when it is free.
* **Lazy Image Logs loading for Solo projects** reduces startup time and memory usage by downloading Image Logs **on demand**, only when they are displayed in user views.
* Project changes arrive over a persistent **WebSocket** connection instead of once-a-second polling, and streaming logs apply only the new points instead of re-downloading the whole curve.

### **[Lock and Private](https://kb.solo.cloud/1.1+Object+Tree).** Protect your work in a shared project.

* **Lockable objects** now include Logs, Calc Logs, Grids, Polygons, Sticks and Folders, alongside Interpretations, Topsets and trajectories.
* **Temporarily Unlock** lets you edit a locked object for a set period without unlocking it for anyone else.
* **Private** adds Wells, Grids, Polygons and Sticks to Interpretations.
* **Well Lists** carry Lock and Private through to their wells - one click for the whole list.
* New Grids, Polygons, Sticks, Wells and Interpretations you create are Private by default until you choose Set Public.

### **New Features & Improvements**

* Open a **Petra, GeoGraphix, Kingdom or Petrel** project in the [Reference Project](https://kb.solo.cloud/3.13+Reference+Project+Tool), see everything inside it in seconds, and bring over just what you need.
* **TVD and TVDSS are editable** in the Topset Spreadsheet, by typing, pasting or importing.
* **Comments** support extended text formatting.
* **Exclude wells in Mapping Mode** - set a well list to Included or Excluded. Excluding a well list will remove wells from being included in mapping data.
* **Undo/Redo** now covers completion stage edits in Map View and Geosteering.
* **Distance to plan in the Log Calculator** - two new Trajectory functions build a log of how far the actual wellbore runs above, below, left or right of the plan at every MD.
* **High-DPI displays** - everything renders at the right size on any display scale.
* **Intersections checkbox** in Slice View hides well/slice-line intersection markers.

### **Performance**

* **Project opening** - big projects with many wells, attributes or calculated logs now open several times faster.
* **Map View and Slice View** draw far more efficiently - big scenes pan smoothly instead of crawling.
* **Lower memory use** on large projects.
* **Group Tree** - mass selection no longer freezes on big projects.
* **Resistivity** - inversions run up to twice as fast, with identical results.
* **Faulted grids** build far faster.

# June 2026

## 11 Jun 2026 - Latest minor update

* 2026.1**.47** and **.48** - Stability & Performance & Bug Fixes

# April 2026

## StarSteer 2026.1 - **Major Updates & New Features**

### **Core Functionality & Interactivity**

* **[Comprehensive Undo/Redo](https://kb.solo.cloud/1.3.7+Tools+Ribbon):** Now available for Grids, Polygons, Sticks, and Target Lines, allowing users to quickly revert or reapply changes in the active session of **map view**.
* **[Geosteering View Layouts](https://kb.solo.cloud/1.1.2+Template+Library):** Save and reuse entire Geosteering View setups—including displayed objects, track formatting, and cross-sections—across any well in a project.
* **[Window Management](https://kb.solo.cloud/1.3.2+Window+Tab):** "Get Window" functionality allows users to copy specific windows from other users.

### **[Well Attributes](https://kb.solo.cloud/2.1+Wells)**

* **Centralized Metadata:** Manage numeric, text, or date metadata directly within StarSteer.
* **Streamlined Data Entry:** Import attributes via external files using matching IDs (API, Name, or Custom) and manage them through a global well attributes spreadsheet.
* **Enhanced Visualization:** Display attributes in Map View, Correlation Panels, and Well Lists. Attribute display now supports selectable various mapping points (Wellhead, Landing, Mid Lateral, or Bottomhole).
* **Solo Integration:** All attributes are fully synchronized with Data Manager in Solo projects.

### **Mapping & 3D Visualization**

* **Map [Underlay](https://kb.solo.cloud/1.2+Windows):** Support for external base layers, including **Google Maps** and public data (Townships, Counties, Sections) from the Solo Data Factory.
* **3D Geomodel Enhancements:** Support visualizing properties, grids, and faults directly in **Slice View**.

  + Extract logs and display along well trajectory from [3D geomodel properties](https://kb.solo.cloud/2.21+3D+Models+Geomodels).
* **Advanced Grid Tools:** Grid Math - Transform Z-values using the "[Adjust Grids Z Values](https://kb.solo.cloud/2.18+Grids)" tool.

  + **Trend Mapping:** Grids now automatically extend to outline boundaries during trend-based mapping.
* **Visual Clarity:** Every fifth grid contour line is now bolded for improved map readability.

### **Completion & Engineering Tools**

* **[Interactive Completion Stages](https://kb.solo.cloud/2.25+Completions):** Modify stages directly on horizontal tracks in Geosteering and Map Views. Includes a new bulk-creation tool for generating multiple stages simultaneously.
* **[Stick Generation](https://kb.solo.cloud/2.24+Sticks):** Create multiple complex sticks instantly between two existing ones.
* **[Stick Fishbones](https://kb.solo.cloud/2.24+Sticks):** Define outline polygons to constrain stick placement.
* **Resistivity Inversion:** All settings and inputs now save to Solo, enabling seamless collaboration and work resumption.

---

## **UI/UX & Efficiency Improvements**

* **[Precision Snapping & Ruler](https://kb.solo.cloud/1.3.2+Window+Tab):** Measurements now snap to objects and axes across Map, Slice, and Geosteering View. (Hold **Alt** to temporarily disable snapping).
* **[Intuitive Navigation](https://kb.solo.cloud/1.2+Windows)** Right-click objects in Map View to access/highlight the same objects in the Object Tree.

  + Use "Jump to Well" in the Object Tree to instantly center the well in the Map View.
* **Global Formatting:** Select a folder or category in the tree to control display settings for all contained objects via the Formats tab.
* **Updated Screenshot Tool:** Enhanced to capture any active window within the workspace.

---

## **Performance & Stability**

* **Optimization:** Faster Map View rendering, project loading, and calculated log generation.
* **Memory Management:** Significantly reduced RAM usage across all workflows.
* **Solo Reliability:** Smaller user profile sizes for faster auto-saving and improved stability for seismic data and large transfers over slow networks.

---

## **Python & Integration**

* **Zero-Setup Python:** The installer now includes all necessary libraries and installs them system-wide. Brand new scripts for polygons and sticks operations also added for the new version.
* **Expanded Python API:** New support for Well Lists, Solo object locking/unlocking, Trajectory Bit Projections, calculated logs, and multi-leg sticks.

![image-20260427-171242.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4764106762/image-20260427-171242.png?version=1&modificationDate=1777309964226&cacheVersion=1&api=v2&width=335&height=301)

# March 2026

## March 13, 2026 - Latest minor updates

* 2025.3.41 and .42

  + Activation code license error fix ("You must finish feature setup").
  + Map View performance & freezing fixes, faster Solo project opening, HTTP/2 protocol option, calculated logs improvements, sleep mode de-auth fix, and bug fixes.

# **December 2025**

## StarSteer 2025.3

[Watch our 3rd Thursday Webinar on the new features on YouTube!](https://youtu.be/BEUd-dW6XZY?si=b6JrATG3B493kAl9)

#### **Headline Features**

* **[Auto-calculated Logs](https://kb.solo.cloud/2.5+Logs)** introduce dynamic, formula-based log generation in the new “Calculator” tab, output curves automatically update whenever input data changes.

  + Real-time recalculation when input logs or trajectories are modified.
  + Build logs from formulas using wells or well lists.
  + Fully supported mathematical, trigonometric, and trajectory-based functions.
  + Conditional expressions and advanced functions: Averaging, Log Splicing, MD Shift, and similar functions for flexible data handling.
  + Check out the [Calculator Library](https://kb.solo.cloud/11.+Calculator+Library) for pre-made functions and formulas
* **[Mapping with Faults](https://kb.solo.cloud/5.6+Mapping)** enables StarSteer users to create grids that honor faults, making Mapping Mode suitable for complex geological settings.

  + Add fault polygons directly to input; each polygon line acts as a vertical fault barrier.
  + All interpolation algorithms are fault-aware and preserve structural discontinuities.
  + Works in both Structure and Property mapping.
* **[Multi-lateral Stick Planning](https://kb.solo.cloud/5.9+Well+Planning)** introduces fast creation of complex well designs, ideal for fish-bone and pitchfork pads.

  + Build fish-bone patterns by attaching sticks to a user defined main wellbore; parent–child hierarchy is preserved automatically.
  + Child sticks inherit updates when the main stick is edited.
  + Define tie-in behavior, DLS, and full trajectory parameters for each stick.
  + Display and edit sticks directly in Slice, Map, or Geosteering Views.
  + Instantly convert any stick into a full well plan.
  + Bulk creation tool generates fishbone legs at once based on length and angle.
* **[Template Library](https://kb.solo.cloud/1.1.2+Template+Library)** is a new organizational tool that allows users to define and save visual preferences. The first category released is the Correlation Panel Layouts.
* **[Correlation Panel Layouts](https://kb.solo.cloud/5.7+Correlation+Panel)** let you save and reuse well display configurations, making it easy to replicate consistent layouts across multiple wells and panels.

  + Save a well’s full visual configuration – logs, scales, colors, and track settings – as a reusable layout.
  + Apply layouts to individual wells via drag-and-drop or to all wells using the context menu.
  + Layouts appear as a separate section in the tree for quick access.
  + Make layouts public so they are available to all users in global and virtual projects.
  + Future releases will allow viewing and editing layout contents after creation.

#### **★ Major New Features & Improvements**

* **[Coordinate System Conversion](https://kb.solo.cloud/6.9+Coordinate+System+Conversion)** is a Solo exclusive feature that allows the transformation of an object’s coordinates between CRS systems: set a project CRS and convert imported data into it.
* **[Completion Visualization in Map View](https://kb.solo.cloud/2.25+Completions)** lets you display stages and attributes directly on the map.
* **[Comments](https://kb.solo.cloud/2.12+Comment+Box)** can now be displayed, moved, edited, and created in **Slice View**.
* **[Well Lists](https://kb.solo.cloud/1.1.1+Group+Tree)** can be **shared** to all users in a project via a context-menu action. “Set Public” will release the well list into the Solo project environment.
* [**Distance Labels option in the Correlation Panel**](/5.7+Correlation+Panel) shows spacing between tops, grids, horizons, and wellheads.
* **[Horizon-Based Zones](https://kb.solo.cloud/1.1+Object+Tree)** can now be created alongside top-based zones, ensuring correct attribute calculations and TVD/TVT visualization in horizontal well sections.

  + Added zone attribute calculation methods: **Net Length** and **Fraction by MD**.
* **[DrillSpot Bit Projection](https://kb.solo.cloud/2.1+Wells)** is now available for Solo wells, providing an automated, precise, multi-point projection based on full drilling data.
* **[Lazy Log Loading for Solo Projects](https://kb.solo.cloud/Solo+StarSteer+Manual)** reduces startup time and memory usage by downloading logs **on demand**, only when they are displayed in user views.

#### **UI/UX Improvements**

* **Auto-hiding Labels in Map View** prevent overlapping object names by hiding collisions dynamically at any zoom level.
* **Interactive Hover Highlighting** makes trajectories, polygons, sticks, target lines, and comments highlight simultaneously in windows and in the tree for immediate visual feedback.

#### **Resistivity inversion**

* **[Fading Factor Layer](https://kb.solo.cloud/5.4+Resistivity)** can now be applied on top of statistical mean Earth Models, allowing low-reliability inversion intervals to be hidden using a simple slider.
* **Statistical Mean Deterministic Inversion** includes improvements to the algorithm for more coherent recovered layers.

#### **Minor Improvements**

* ‘New Area’ button in Well Planning now remembers your last configuration. You can also **[save and load area setups](https://kb.solo.cloud/5.9+Well+Planning?updated_at=1766074411909)** as templates when building similar pads.
* **[Well Planning Area Polygon Saving](https://kb.solo.cloud/5.9+Well+Planning?updated_at=1766074411909)**adds a ribbon toggle that preserves the well-planning area polygon and buffer zone when generating sticks.
* **Multi-typewell Geosteering Improvements:**

  + Added status icons for matched top–horizon pairs in the vertical track.
  + Added the ability to place a typewell in the vertical track to align lateral data using its tops without displaying its logs.
* **Top Name Visibility Controls** allow Map View to hide top names and show only value labels for cleaner display customization.
* **[Trajectory Intersection Markers](https://kb.solo.cloud/1.2+Windows)** in Slice View highlight slice-plane intersections with square icons, helping distinguish true intersections from projections.
* **Completion Data Pasting** enables pasting completion stages directly into the completions spreadsheet.
* **High Increment Contours** now support isoline increments above 300, enabling correct display for large regional grids.
* **3D Grid Operations** now include support for *To outline* and *To grid* actions on 3D model grids
* **Large 3D Model Support** allows working with 3D models exceeding 1.5 GB.
* **Spreadsheet Log Editing** now supports deleting log and mudlog values and writing undefined values.
* **Comment No-Line Style** improves readability in tight layouts; combined with *No Fill*, the first line always remains visible while additional lines are truncated.
* **[Web Product View Buttons](https://kb.solo.cloud/1.3.2+Window+Tab)** in the Window ribbon provide quick access to Data Manager Gun Barrel, selected DrillSpot views, and TLog.
* **New Fill Patterns** were added for mudlogs, horizons, and tops.
* **Continuous-Inclination Bit Projection Improvements** make the algorithm more reliable by better handling spikes and anomalies.

#### **Performance & Bugs**

* **Faster Trajectory Rendering** makes displaying large numbers of trajectories in Map View significantly quicker.
* **GPU Stability Fix** resolves an old GPU-related issue that caused random crashes.

**General Improvements** include various bug fixes and reliability enhancements.

# **September 2025**

## StarSteer 2025.2

#### **Headline Features**

* [**Geosteering with multiple typewells**](/7.+Multi-Typewell+Best+Practices) just got smarter. Lateral logs are now automatically adjusted to match formation thicknesses across typewells — no more [Typewell Referencing](/5.1+Typewell+Referencing) mode and shifts.
* [**Creating Solo projects**](/Accessing+the+Admin+Panel+in+Starsteer+Documentation) is now as simple as clicking "Save As." Any user can create and share projects with the team without admin rights.
* [**Display and create well plans directly from sticks**](/5.9+Well+Planning) with a new trajectory option. Full path control and instantly preview the result in real time. The same logic now applies to multi-waypoint target lines.
* [**3D Geomodels**](/2.21+3D+Models+Geomodels) are now available **in Solo projects**. Stream large models piece-by-piece in cross-section, and show multiple models at once. This feature requires the Solo Seismic license.

#### **★ Major New Features & Improvements**

* [**Easily duplicate Correlation Panel, Map or Slice Views**](/1.3.2+Window+Tab) with the same layout and content.
* An **AI assistant for writing StarSteer scripts** is now built right into the Python window. Just type your request and get scripts back instantly.
* A new [**Filter by Owner**](/1.1+Object+Tree) option lets you view only your interpretations and topsets — or focus on specific team members’ work.
* [**Cursor tracking**](/1.3.2+Window+Tab) now works across more views. In addition to Geosteering and Map View, you can now see the live cursor position in the **Correlation Panel** and **Slice View**.
* [**Image logs**](/2.11+Image+Logs) **and** [**comments**](/2.12+Comment+Box) are now **supported in typewells** and can be displayed in the Geosteering cross-section and Correlation Panel.
* **Multi-user authentication** is now supported in StarSteer. Add multiple Solo accounts and switch between them directly from the Solo menu.
* [**Extended Python API**](/Python+Script+Database) gives you full access to Topset Zones, Completion Stages, and their attributes.

#### **Correlation Panel**

* [**Correlation Panels** can now be sent to **StarLite**](/1.3.2+Window+Tab) — just like geosteering views. One click from the Correlation ribbon, and your panel is ready in the browser.
* [**Save and restore the home view in the Correlation Pane**l](/1.3.7+Tools+Ribbon), including domain scale, well positions, and top alignment for newly added wells.
* [**Display logs and their numeric values at once**](/5.7+Correlation+Panel).

#### **Slice View**

* Slice View now [**supports polygon display**](/1.2+Windows) with and without elevation: zero-elevation polygons are shown as vertical boundaries, while 3D polygons are projected onto the slice line plane and **can be interactively edited**.
* Need a [**slice along a stick**](/1.2+Windows)? Right-click the stick and create a Slice View that stays synced as you move it around. You can also **edit the stick** directly from Slice View.

#### **UI/UX Improvements**

* **Group Tree items are now searchable** through the main search bar.
* **Enhanced Object Tree**: consistent checkboxes and visual lines **make hierarchy easier to read**.
* **Edit objects faster** in Geosteering and Map View: **just double-click** target lines, sticks, polygons or comments.
* **Dropdown lists are now searchable and show folder hierarchy**, improving both speed and clarity when selecting.
* **Grids now support copy/paste of style**. Apply consistent formatting across multiple grids in seconds.
* **Project navigation** is now more informative and efficient:

  + **Feed streaming** status is now shown per project in the project list.
  + Option to **hide local projects** from the project list.
  + File → Recent Projects now include Solo projects.
  + **Icons** help distinguish project types.

#### **Resistivity inversion**

* Multi-layer inversion now includes a [speed setting](/5.4+Resistivity). Express mode accelerates processing by up to 50× (DAR) or 10× (UDAR), making it ideal for real-time drilling.
* **Log setup for Forward Modelling and Multi-layer Inversion** is streamlined: apply presets and pick logs from specific folders in the well.
* Stochastic and deterministic algorithms have been improved to ensure a broader selection of models is included in the P10/P50/P90 Earth Models.
* Multi-layer Resistivity Mode now supports **BoundaryTracker uSlim tool**.
* Modeled resistivity logs are now stored under tool-specific folders in the Earth Model, making navigation and review easier.

#### **Minor Improvements**

* **All wellhead data** is now visible and editable **in well list spreadsheets**, with full copy-paste support.
* **Create Well plan + Lateral** option lets you import a trajectory file and automatically build a lateral with its well plan and populated wellheads.
* **Mapping now supports complex outlines** - final grids are accurately cropped.
* Well-specific spreadsheets now clearly display the well name in the title bar area.
* No need to select horizons manually — Zone Statistic now includes starred top and bottom horizons by default.
* **Create zones directly from selected tops** via the Topset context menu — works in both the Object and Group trees.
* **Zones** can now be created and used **on Toe-Up wells** — previously, such zones were treated as invalid.
* **Zone Attributes and Completion Stages** now support **above/below well** display and include a **width slider**.
* **Custom Format logic has been updated** for better object display control and multi-user usability:

  + **MD ranges** for logs, mudlogs, and image logs are now supported inside custom formats, allowing different display intervals per window.
  + Custom formats are downloaded when opening a project with a different user profile.
  + Periodic auto-saving ensures custom format changes are preserved without closing the project.
* New Map View windows now open with Slice and Correlation lines turned off by default — for a cleaner starting view.
* New Python Scripts:

  + **Calculate footage calls** from polygons and sticks
  + **Create Completion Stages** in the given MD interval with fixed length and gap
  + **Create ellipses** around Completion Stages at a given offset.

#### **Performance**

* Opening large projects with lots of comments and horizons is now much quicker.
* Bulk object operations like deletion, creation, and format editing now execute faster, especially in large projects.
* The algorithm for updating seismic display in Geosteering has been reworked to improve responsiveness during trajectory edits.
* Various bug fixes.

# **June 2025**

With the ability of [Feed - email parsing](/Email+Parsing) to extract information from [DDR (Daily Drilling Reports) data](/DDR+Streaming), these daily reports can now be displayed as comments along the wellbore.

# **April 2025**

## **StarSteer 2025.1**

In [StarSteer 2025.1,](/StarSteer) you now can display completions and their properties along the wellbore and in tracks. The new property mapping feature will allow you to use zones and their attributes directly from the group tree.

Interpretations and topsets will have assigned owners, ensuring clear visibility into data ownership. You will also be able to create as many map windows as needed to view different datasets simultaneously. Additionally, grids will gain a new smudge tool and a smoothing operation, giving you greater control over your mapping.

Check out all the StarSteer 2025.1 features listed below.

#### Mapping Mode & Grids

* **[Property Mapping](https://kb.solo.cloud/5.6+Mapping?updated_at=1747426671452#:~:text=Property%20Mapping%2D%20New%20to%202025.1)** is a new mapping mode:

  + **Drag’n’drop zones** directly onto the ribbon menu to build property maps.
  + **Select a zone attribute** to generate a map.
  + Use an **inclination filter** to exclude attributes in the lateral part of the well.
* **[Create thickness maps](https://kb.solo.cloud/2.18+Grids#:~:text=Create%20an%20thickness%20map)** by right-clicking on selected structural grids in the object tree.
* **[Grid Averaging](https://kb.solo.cloud/2.18+Grids#:~:text=as%20New%20Grid.-,Averaging%3A,-Use%20slide%20bar)** is a new operation that smooths an entire grid or a selected area inside or outside a polygon.
* **[Smudge Tool](https://kb.solo.cloud/2.18+Grids#:~:text=from%20your%20grids-,Smudge%20Tool,-%3A%20Editing%20tool)** is a new editing tool for manually drawing isolines.
* **[Grid Stats](https://kb.solo.cloud/2.18+Grids#:~:text=manually%20drawing%20isolines.-,Grid%20Statistics,-displays%20dimension%2C%20rotation)** (dimensions, rotation, cell count) can be found in the Grid Format tab.
* **Display Grid Nodes** to visualize cells on a map from the Grid Format tab.

#### Completions

* The new [**Completions**](/2.25+Completions) object is here!
* [**Import**](/3.18+Completions+Import) completion stages with attributes from spreadsheets.
* [**Display completion stages and their properties**](/3.18+Completions+Import)in the Correlation Panel and Geosteering Window.

#### Slice View

* Display **sticks**, **target lines** and **logs** along the wellbores in the Slice View.
* When creating a new Slice View, objects crossed by the slice line in the Map View will be displayed automatically.
* Save and restore the home view by clicking the **Home** button in the toolbar.

#### Major New Features & Improvements

* [**Owners**.](/Solo+StarSteer+Manual) Assign Solo users as owners of interpretations and topsets. Owners can lock/unlock their objects.
* [**Multiple Map Views**.](/1.2+Windows) Similar to Correlation Panels and Slice Views, you can now open unlimited independent map windows.
* [**Zones and attributes** **in Tracks**.](/5.7+Correlation+Panel) Zones and attributes can now be displayed in the Correlation Panel and in the Geosteering Window.
* [**Log Aliasing**.](/1.1.1+Group+Tree) Replace Log names with Log Family names in the Object Tree and views using a new option in the Log Family format tab.
* [**Stick corridor.**](/2.24+Sticks)Display in Map View to analyze well spacing and avoid collisions.
* [**Stick VS**](/2.24+Sticks)**.** A new column in the Stick spreadsheet calculates the distance along azimuth VS from SHL to TD.

#### UI/UX Improvements

* Choose which Correlation or Slice linesto display in Map View from the Window tab.
* Well Planning Mode now allows quick distance measurement between planned sticks when hovering the mouse and editing the azimuths of stick fans.
* Top Names in Log Tracks are no longer duplicated on each track.
* Zone Attributes have been moved to the zone level in the Object Tree for easier access.

#### Solo

* StarSteer now **remembers your login details** for quick access to Solo projects.
* **Open your recent projects** from the refreshed Solo Projects window.
* Open StarSteer projects with streaming wells from Boss Dashboard on solo.cloud.

#### Resistivity inversion

* Faster stochastic and deterministic algorithms.
* Resolved the issue of inversion results extending beyond the calculation interval.
* Misfit and confidence inversion logs are now saved in a separate folder for better data organization.

#### Minor Improvements

* **Rogii Standard Report**. Manual **comment entry** is now replaced by selecting a well's comment object. The last comment by MD auto-prints on the first page.
* Right-click on a log header to view logs in **linear scale on logarithmic tracks** in the Correlation Panel and Geosteering Window.
* **Improved detection of grid boundaries** (Grid-to-outline, import of irregular grids) and better cropping by complex polygon outlines.
* The **Well Format** tab now displays the date and user responsible for modifying trajectory and well headers in **Solo**.
* **Bulk LAS file import** now loads error-free files even when some contain errors.
* A working **Solo** project prevents the computer from going to sleep.
* **Copying in Well List spreadsheets** is now supported.
* **Polygons, anchors, grid input labels in Map View, and polygon spreadsheet values** now allow more digits after the decimal point.

#### Performance & Calculations

* **Enhanced Multi-Well Auto Steer**: More precise auto-top detection with fewer missed wells.
* Faster opening of Solo projects with cached objects and local projects.
* Faster deletion of a large number of objects.
* Faster creation of Well Lists in projects with many wells.
* Various bug fixes.