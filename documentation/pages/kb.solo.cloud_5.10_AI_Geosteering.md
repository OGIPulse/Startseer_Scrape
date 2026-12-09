# ROGII | Help Resources

Source: https://kb.solo.cloud/5.10+AI+Geosteering

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [5. Modes & Modules](/5.+Modes+Modules)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

5.10 AI Geosteering

# **Introduction**

**AI Geosteering** is a new Rogii product built on computer vision technology. It automatically interprets a drilling well and writes the result into a dedicated **AI\_Geosteering** interpretation in your Solo project. Unlike [Auto Steer](/5.3+Auto+Steer), it runs as a cloud service outside your StarSteer session, so the calculation continues even when StarSteer is closed.

![image-20260928-070246.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6614155265/image-20260928-070246.png?version=1&modificationDate=1790578969378&cacheVersion=1&api=v2&width=760&height=86)

AI Geosteering is available for **Solo projects only** and must be enabled for your company. For more information or to be set up with AI Geosteering, please contact [support@rogii.com](mailto:support@rogii.com)

# **Requirements**

The page checks that the well is located within the area covered by the trained AI models and that the following items are met:

* **Well is landed:** The well has reached the landing point.
* **Starred Interpretation:** The well has a starred interpretation.
* **Gamma log:** A gamma ray log is found in the well.
* **Linked Typewell:** A typewell is linked to the starred interpretation.
* **Gamma typelog:** A gamma ray typelog is found in the linked typewell.

Met items get a green check mark and show the object that will be used; missing items get a red cross.

If anything is missing, fix the data in StarSteer and click **Refresh**. When all items are green, the **Start** button becomes available.

![image-20260928-065917.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6614155265/image-20260928-065917.png?version=1&modificationDate=1790578760083&cacheVersion=1&api=v2&width=352&height=356)

---

# **Opening AI Geosteering**

Open a Solo project, activate the well and click **AI Geosteering** in the main menu. The AI Geosteering page (aigeosteering.solo.cloud) opens in your browser with the project and active well already selected. Sign in with your Solo account if prompted.

The button requires create/update access to Solo objects (Manager, P\_Interpreter and Interpreter roles). For other roles and in local projects, it is disabled.

---

# **Running AI Geosteering**

After you click **Start**, the **AI\_Geosteering** interpretation is created in the well: a copy of the starred interpretation (trimmed by the Ignore last feet value) followed by the AI-calculated part. AI Geosteering recalculates every 5 minutes when new trajectory data arrives and rewrites the whole interpretation each time, always using the current state of the starred interpretation.

**Only one AI Geosteering process can run per well.** A colleague who opens the page for the same well sees the running process and its log.

---

# **When AI Geosteering Stops**

The calculation runs until you click **Stop**, or stops automatically with a message in the log when an input object (starred interpretation, log, typewell or typelog):

* Is deleted
* The AI\_Geosteering interpretation is locked
* The project is deleted
* The well is no longer landed
* No new trajectory data arrives for more than 5 days

Locking the starred interpretation, deleting the AI\_Geosteering interpretation (it is created again on the next update) or closing the project in StarSteer **does not stop the calculation**